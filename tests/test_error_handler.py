import unittest
from unittest.mock import patch

from core.error_handler import ErrorHandler


class ErrorHandlerTests(unittest.TestCase):
    def setUp(self):
        with patch("core.error_handler.logging.FileHandler"):
            self.handler = ErrorHandler()
        self.handler.recent_errors = [
            {"time": "2026-12-01T10:00:00", "func": "first", "error": "one"},
            {"time": "2026-12-01T10:01:00", "func": "second", "error": "two"},
            {"time": "2026-12-01T10:02:00", "func": "third", "error": "three"},
        ]

    def test_recent_errors_returns_newest_entries(self):
        self.assertEqual([item["func"] for item in self.handler.get_recent_errors(2)], ["second", "third"])

    def test_recent_errors_returns_copies(self):
        result = self.handler.get_recent_errors()
        result[0]["error"] = "changed"
        self.assertEqual(self.handler.recent_errors[0]["error"], "one")

    def test_recent_errors_rejects_invalid_limit(self):
        with self.assertRaises(ValueError):
            self.handler.get_recent_errors(0)

    def test_clear_errors_keeps_log_file_setting(self):
        log_file = self.handler.log_file
        self.handler.clear_errors()
        self.assertEqual(self.handler.recent_errors, [])
        self.assertEqual(self.handler.log_file, log_file)


if __name__ == "__main__":
    unittest.main()
