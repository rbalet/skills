"""Verify a known GitHub issue using read-only GitHub requests."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import subprocess
import sys


ISSUE_URL = re.compile(r"https://github\.com/([\w-]+)/([\w.-]+)/issues/([1-9][0-9]*)", re.ASCII)
PROJECT_URL = re.compile(r"https://github\.com/(?:orgs|users)/[\w-]+/projects/[1-9][0-9]*", re.ASCII)
RELATIONS = {
    "parent": "parent",
    "sub_issue": "sub_issues",
    "blocked_by": "dependencies/blocked_by",
    "blocks": "dependencies/blocking",
}


def issue_url(value):
    match = ISSUE_URL.fullmatch(value)
    if not match or match[2] in {".", ".."}:
        raise argparse.ArgumentTypeError("expected https://github.com/OWNER/REPO/issues/NUMBER")
    return value


def nonempty(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("expected a nonempty value")
    return value


def read_api(path, paginated=False):
    command = ["gh", "api", "--hostname", "github.com", "--method", "GET"]
    if paginated:
        command.extend(["--paginate", "--slurp"])
    result = subprocess.run(command + [path], capture_output=True, timeout=60)
    if result.returncode:
        status = re.search(rb"HTTP (\d{3})", result.stderr)
        raise ValueError("HTTP " + status[1].decode() if status else "gh api failed")
    try:
        data = json.loads(result.stdout)
    except (ValueError, UnicodeError):
        raise ValueError("invalid API response") from None
    if paginated:
        if not isinstance(data, list) or not data or not all(isinstance(page, list) for page in data):
            raise ValueError("incomplete pagination")
        return [issue for page in data for issue in page]
    return data


def member_status(records, key, expected):
    if not isinstance(records, list):
        return "unverified"
    values = set()
    complete = True
    for record in records:
        value = record.get(key) if isinstance(record, dict) else None
        if isinstance(value, str) and value:
            values.add(value.casefold())
        else:
            complete = False
    if all(item.casefold() in values for item in expected):
        return "verified"
    return "missing" if complete else "unverified"


PROJECT_QUERY = """
query($owner:String!, $repo:String!, $number:Int!, $endCursor:String) {
  repository(owner:$owner, name:$repo) {
    issue(number:$number) {
      projectItems(first:50, after:$endCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          project {
            url
            start:field(name:"Start date") { ... on ProjectV2Field { dataType } }
            end:field(name:"End date") { ... on ProjectV2Field { dataType } }
            priority:field(name:"Priority") { ... on ProjectV2SingleSelectField { dataType } }
          }
          start:fieldValueByName(name:"Start date") { ... on ProjectV2ItemFieldDateValue { date } }
          end:fieldValueByName(name:"End date") { ... on ProjectV2ItemFieldDateValue { date } }
          priority:fieldValueByName(name:"Priority") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
        }
      }
    }
  }
}
"""


def project_gaps(args, owner, repo, number):
    command = ["gh", "api", "--hostname", "github.com", "graphql", "--paginate", "--slurp",
               "-f", "query=" + PROJECT_QUERY, "-f", "owner=" + owner, "-f", "repo=" + repo,
               "-F", "number=" + number]
    result = subprocess.run(command, capture_output=True, timeout=60)
    unknown = {"project": "unverified"}
    if result.returncode:
        return unknown
    try:
        pages = json.loads(result.stdout)
        if not pages or any("errors" in page for page in pages):
            return unknown
        groups = [page["data"]["repository"]["issue"]["projectItems"] for page in pages]
        if groups[-1]["pageInfo"]["hasNextPage"] is not False:
            return unknown
        matches = [item for group in groups for item in group["nodes"]
                   if item["project"]["url"].casefold() == args.project.casefold()]
        if not matches:
            return {"project": "missing"}
        if len(matches) != 1:
            return unknown
        item = matches[0]
        gaps = {}
        for field, expected in (("start", args.start_date), ("end", args.end_date),
                                ("priority", args.priority)):
            kind, key = ("SINGLE_SELECT", "name") if field == "priority" else ("DATE", "date")
            definition = item["project"].get(field)
            value = item.get(field)
            if (not definition or definition.get("dataType") != kind or field not in item
                    or (value is not None and not isinstance(value.get(key), str))):
                gaps[field] = "unverified"
            elif (value[key] if value is not None else "unset") != expected:
                gaps[field] = "missing" if value is None else "mismatch"
        return gaps
    except (ValueError, TypeError, KeyError, AttributeError):
        return unknown


def verify(args, expected_body):
    owner, repo, number = ISSUE_URL.fullmatch(args.url).groups()
    path = f"repos/{owner}/{repo}/issues/{number}"
    gaps = {}
    issue = read_api(path)
    actual_url = issue.get("html_url") if isinstance(issue, dict) else None
    if not isinstance(actual_url, str) or not actual_url:
        return {"issue": "unverified"}
    if actual_url.casefold() != args.url.casefold() or "pull_request" in issue:
        return {"issue": "mismatch"}

    if args.title is not None:
        title = issue.get("title")
        if not isinstance(title, str) or not title.strip():
            gaps["title"] = "unverified"
        elif title != args.title:
            gaps["title"] = "mismatch"

    if expected_body is not None:
        if "body" not in issue or not isinstance(issue["body"], (str, type(None))):
            gaps["body"] = "unverified"
        elif (issue["body"] or "").replace("\r\n", "\n") != expected_body:
            gaps["body"] = "mismatch" if issue["body"] else "missing"

    if args.type is not None:
        if "type" in issue and issue["type"] is None:
            gaps["type"] = "missing"
        elif not isinstance(issue.get("type"), dict) or not isinstance(issue["type"].get("name"), str):
            gaps["type"] = "unverified"
        elif issue["type"]["name"] != args.type:
            gaps["type"] = "mismatch"

    if args.assignee:
        assignment = member_status(issue.get("assignees"), "login", args.assignee)
        if assignment != "verified":
            gaps["assignees"] = assignment

    if args.project:
        try:
            gaps.update(project_gaps(args, owner, repo, number))
        except (OSError, subprocess.TimeoutExpired) as error:
            gaps["project"] = "unverified: " + read_error(error)

    for relation, endpoint in RELATIONS.items():
        expected = getattr(args, relation)
        if not expected:
            continue
        try:
            if relation == "parent":
                parent = read_api(f"{path}/{endpoint}")
                status = member_status([parent], "html_url", [expected])
                if status == "missing":
                    status = "mismatch"
            else:
                records = read_api(f"{path}/{endpoint}?per_page=100", paginated=True)
                status = member_status(records, "html_url", expected)
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            status = "unverified: " + read_error(error)
        if status != "verified":
            gaps[relation] = status
    return gaps


def read_error(error):
    if isinstance(error, ValueError):
        return str(error)
    if isinstance(error, subprocess.TimeoutExpired):
        return "read timed out"
    return "gh unavailable"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", type=issue_url)
    parser.add_argument("--title", type=nonempty, help="exact issue title")
    parser.add_argument("--body-file", type=Path, help="final submitted Markdown")
    parser.add_argument("--type", type=nonempty, help="expected native type name")
    parser.add_argument("--assignee", action="append", type=nonempty, help="required login (repeatable)")
    parser.add_argument("--parent", type=issue_url)
    for name in ("--sub-issue", "--blocked-by", "--blocks"):
        parser.add_argument(name, action="append", type=issue_url, help="expected issue URL (repeatable)")
    parser.add_argument("--project", help="organization or user project URL without /views/...")
    for name in ("--start-date", "--end-date", "--priority"):
        parser.add_argument(name, type=nonempty, help="expected project value or unset")
    args = parser.parse_args()
    fields = (args.start_date, args.end_date, args.priority)
    if args.project is not None or any(value is not None for value in fields):
        if not PROJECT_URL.fullmatch(args.project or "") or not all(fields):
            parser.error("provide --project, --start-date, --end-date and --priority together")
        for value in fields[:2]:
            if value != "unset":
                try:
                    if date.fromisoformat(value).isoformat() != value:
                        raise ValueError
                except ValueError:
                    parser.error("expected YYYY-MM-DD or unset")
    expected_body = None
    if args.body_file is not None:
        try:
            expected_body = args.body_file.read_bytes().decode("utf-8").replace("\r\n", "\n")
        except (OSError, ValueError):
            parser.error("could not read --body-file as UTF-8")

    try:
        gaps = verify(args, expected_body)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        gaps = {"issue": "unverified: " + read_error(error)}
    print(json.dumps({"url": args.url, "verified": not gaps, "gaps": gaps}))
    return int(bool(gaps))


if __name__ == "__main__":
    sys.exit(main())
