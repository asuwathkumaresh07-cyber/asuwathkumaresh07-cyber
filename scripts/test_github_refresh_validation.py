from datetime import date
import unittest
from refresh_live_stats import validate_github_refresh


class GitHubRefreshValidationTests(unittest.TestCase):
    def test_recent_history_is_not_erased_by_empty_response(self):
        with self.assertRaisesRegex(ValueError,'all-zero'):
            validate_github_refresh({'2026-12-14':0},{'submissions':{'2026-12-13':4}},date(2026,12,14))

    def test_genuinely_empty_history_is_allowed(self):
        validate_github_refresh({'2026-12-14':0},{'submissions':{}},date(2026,12,14))

    def test_expired_history_does_not_prevent_zero_calendar(self):
        validate_github_refresh({'2026-12-14':0},{'submissions':{'2025-01-01':4}},date(2026,12,14))

    def test_nonempty_update_is_allowed(self):
        validate_github_refresh({'2026-12-14':2},{'submissions':{'2026-12-13':4}},date(2026,12,14))


if __name__=='__main__':
    unittest.main()
