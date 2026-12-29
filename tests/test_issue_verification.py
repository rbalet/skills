import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "plugins/raphael-balet/skills/report-issue/scripts/verify_issue.py"
URL = "https://github.com/example/project/issues/17"
PATH = "repos/example/project/issues/17"
RELATED = "https://github.com/example/other/issues/3"


class IssueVerificationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.body = self.root / "body.md"
        self.body.write_text("private draft\n")
        self.metadata = ("--body-file", str(self.body), "--type", "Bug", "--assignee", "owner")
        self.issue = {
            "html_url": URL,
            "body": "private draft\r\n",
            "type": {"name": "Bug"},
            "assignees": [{"login": "Owner"}, {"login": "triage"}],
        }
        self.responses = {PATH: self.issue}
        fake_gh = self.root / "gh"
        fake_gh.write_text(
            "#!" + sys.executable + "\n"
            "import json, sys\n"
            "from pathlib import Path\n"
            "if sys.argv[4] == 'graphql':\n"
            "    assert '--paginate' in sys.argv and '--slurp' in sys.argv\n"
            "    assert 'query=\\nquery(' in sys.argv[8] and 'mutation' not in sys.argv[8]\n"
            "    print(json.dumps(json.loads(Path(__file__).with_name('reads.json').read_text())['graphql']))\n"
            "    sys.exit(0)\n"
            "assert sys.argv[1:6] == ['api', '--hostname', 'github.com', '--method', 'GET']\n"
            "path = sys.argv[-1]\n"
            "pages = ['--paginate', '--slurp'] if '?per_page=' in path else []\n"
            "assert sys.argv[6:-1] == pages\n"
            "data = json.loads(Path(__file__).with_name('reads.json').read_text())\n"
            "if path not in data:\n"
            "    print('gh: Not Found (HTTP 404)', file=sys.stderr)\n"
            "    sys.exit(1)\n"
            "print(json.dumps(data[path]))\n"
        )
        fake_gh.chmod(0o700)

    def run_verifier(self, *extra, status):
        (self.root / "reads.json").write_text(json.dumps(self.responses))
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), URL, *extra],
            capture_output=True, text=True, env=dict(os.environ, PATH=str(self.root)),
        )
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        self.assertNotIn("private draft", result.stdout)
        if status == 2:
            self.assertEqual(result.stdout, "")
            self.assertIn("error:", result.stderr)
            return
        receipt = json.loads(result.stdout)
        self.assertEqual(receipt["url"], URL)
        self.assertEqual(receipt["verified"], status == 0)
        return receipt["gaps"]

    def test_issue_identity_alone_requires_no_metadata(self):
        self.responses[PATH] = {"html_url": URL}
        self.assertEqual(self.run_verifier(status=0), {})

    def test_independent_field_checks(self):
        for field, args, gap in [
            ("body", ("--body-file", str(self.body)), "body"),
            ("type", ("--type", "Bug"), "type"),
            ("assignees", ("--assignee", "owner"), "assignees"),
        ]:
            with self.subTest(field=field):
                self.responses[PATH] = {"html_url": URL, field: self.issue[field]}
                self.assertEqual(self.run_verifier(*args, status=0), {})
                del self.responses[PATH][field]
                self.assertEqual(self.run_verifier(*args, status=1), {gap: "unverified"})

    def test_empty_body_is_an_explicit_expectation(self):
        self.body.write_text("")
        args = ("--body-file", str(self.body))
        self.assertEqual(self.run_verifier(*args, status=1), {"body": "mismatch"})
        self.issue["body"] = None
        self.assertEqual(self.run_verifier(*args, status=0), {})

    def test_exact_title(self):
        title = "Review 2027-03-01"
        self.assertEqual(self.run_verifier("--title", title, status=1), {"title": "unverified"})
        self.issue["title"] = title
        self.assertEqual(self.run_verifier("--title", title, status=0), {})
        self.assertEqual(self.run_verifier("--title", title.lower(), status=1), {"title": "mismatch"})

    def test_invalid_fields_and_incomplete_project_arguments(self):
        url = "https://github.com/users/example/projects/22"
        fields = ("--start-date", "unset", "--end-date", "unset", "--priority", "P1")
        for args in [
            ("--title", " "), ("--assignee", ""), ("--type", " "),
            ("--body-file", str(self.root / "missing.md")), ("--parent", "bad-url"),
            ("--project", url), fields, ("--project", url, *fields[:-2]),
            ("--project", url + "/views/1", *fields),
            ("--project", url, "--start-date", "2027-02-29", *fields[2:]),
        ]:
            with self.subTest(args=args):
                self.run_verifier(*args, status=2)

    def test_project_fields(self):
        item = {"project": {"start": {"dataType": "DATE"},
                            "end": {"dataType": "DATE"}, "priority": {"dataType": "SINGLE_SELECT"}}}
        group = {"pageInfo": {"hasNextPage": False}, "nodes": [item]}
        self.responses["graphql"] = [{"data": {"repository": {"issue": {"projectItems": group}}}}]
        self.issue["title"] = "Review 2027-03-01"
        for owner, start, end, priority in [
            ("orgs", None, "2027-01-07", "P1"),
            ("users", "2027-02-01", "2027-02-28", None),
            ("orgs", None, None, "P2"),
        ]:
            url = f"https://github.com/{owner}/example/projects/22"
            item["project"]["url"] = url
            item.update(start=start and {"date": start}, end=end and {"date": end},
                        priority=priority and {"name": priority})
            args = ["--project", url, "--start-date", start or "unset",
                    "--end-date", end or "unset", "--priority", priority or "unset"]
            self.assertEqual(self.run_verifier(*args, status=0), {})
        item.update(start={"date": "2027-01-01"}, priority=None)
        del item["end"]
        self.assertEqual(self.run_verifier(*args, status=1),
                         {"start": "mismatch", "end": "unverified", "priority": "missing"})
        group["nodes"] = []
        self.assertEqual(self.run_verifier(*args, status=1), {"project": "missing"})
        self.responses["graphql"] = [{"errors": [{"message": "scope"}]}]
        self.assertEqual(self.run_verifier(*args, status=1), {"project": "unverified"})

    def test_metadata_and_paginated_native_relationships(self):
        related = {"html_url": RELATED}
        self.responses[PATH + "/parent"] = related
        for endpoint in ("sub_issues", "dependencies/blocked_by", "dependencies/blocking"):
            self.responses[PATH + "/" + endpoint + "?per_page=100"] = [[{"html_url": URL}], [related]]
        gaps = self.run_verifier(*self.metadata, "--parent", RELATED, "--sub-issue", RELATED, "--blocked-by",
                                 RELATED, "--blocks", RELATED, status=0)
        self.assertEqual(gaps, {})

    def test_absent_fields_and_failed_native_lookup_are_unverified(self):
        del self.issue["type"]
        self.issue["assignees"] = [{}]
        gaps = self.run_verifier(*self.metadata, "--parent", RELATED, status=1)
        self.assertEqual(gaps, {"assignees": "unverified", "type": "unverified",
                                "parent": "unverified: HTTP 404"})

    def test_known_gaps_and_extra_assignees(self):
        self.issue.update(body="changed", type=None)
        self.responses[PATH + "/dependencies/blocking?per_page=100"] = [[]]
        gaps = self.run_verifier(*self.metadata, "--assignee", "other", "--blocks", RELATED, status=1)
        self.assertEqual(gaps, {"body": "mismatch", "type": "missing",
                                "assignees": "missing", "blocks": "missing"})

    def test_wrong_issue_or_pr_never_verifies(self):
        self.issue["html_url"] = RELATED
        self.assertEqual(self.run_verifier(status=1), {"issue": "mismatch"})
        self.issue.update(html_url=URL, pull_request={})
        self.assertEqual(self.run_verifier(status=1), {"issue": "mismatch"})

    def test_unavailable_issue_remains_pending(self):
        self.responses.clear()
        self.assertEqual(self.run_verifier(status=1), {"issue": "unverified: HTTP 404"})

    def test_incomplete_page_result_cannot_prove_a_missing_relationship(self):
        self.responses[PATH + "/sub_issues?per_page=100"] = []
        self.assertEqual(self.run_verifier("--sub-issue", RELATED, status=1),
                         {"sub_issue": "unverified: incomplete pagination"})


if __name__ == "__main__":
    unittest.main()
