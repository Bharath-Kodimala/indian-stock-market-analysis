import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ApprovalSafetyTests(unittest.TestCase):
    def test_approval_page_exists_and_requires_issue_comments(self):
        page = (ROOT / "approval.html").read_text(encoding="utf-8")
        self.assertIn("Open Issue #1", page)
        self.assertIn("/approve", page)
        self.assertIn("/reject", page)
        self.assertIn("No public button", page)

    def test_approval_workflow_is_owner_issue_restricted(self):
        workflow = (ROOT / ".github" / "workflows" / "approval-review.yml").read_text(encoding="utf-8")
        self.assertIn("github.event.issue.number == 1", workflow)
        self.assertIn("github.event.comment.user.login != github.repository_owner", workflow)
        self.assertIn("process_approval.py", workflow)
        self.assertIn("live_enabled", workflow.replace("live_enabled", "live_enabled"))

    def test_approval_processor_does_not_enable_live_trading(self):
        processor = (ROOT / "scripts" / "process_approval.py").read_text(encoding="utf-8")
        self.assertIn('"live_enabled": False', processor)
        self.assertIn('"scope": "research_review_only"', processor)
        self.assertIn("if __name__ == \"__main__\"", processor)


if __name__ == "__main__":
    unittest.main()
