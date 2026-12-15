import unittest
from urllib.parse import urlsplit, parse_qs
from project_status import display_status, latest_commit_at

NOW = "2026-12-15T23:00:00Z"

class ProjectStatusTests(unittest.TestCase):
    def test_exactly_five_days_is_working(self):
        self.assertEqual(display_status("active", "2026-12-10T23:00:00Z", NOW), "active")

    def test_more_than_five_days(self):
        self.assertEqual(display_status("active", "2026-12-10T22:59:59Z", NOW), "analysing")

    def test_first_commit_promotes_planned(self):
        self.assertEqual(display_status("planned", "2026-12-15T07:00:00Z", NOW), "active")

    def test_planned_with_old_commit_is_analysing(self):
        self.assertEqual(display_status("planned", "2026-12-09T23:00:00Z", NOW), "analysing")

    def test_resumed_activity(self):
        self.assertEqual(display_status("analysing", "2026-12-15T20:00:00Z", NOW), "active")

    def test_terminal_states_never_change(self):
        for state in ("completed", "closed", "documented", "academic"):
            for date in ("2026-01-01T00:00:00Z", "2026-12-15T20:00:00Z"):
                self.assertEqual(display_status(state, date, NOW), state)

    def test_unknown_invalid_or_future_activity(self):
        for state in ("planned", "active", "analysing"):
            for value in (None, "invalid", "2026-12-16T00:00:00Z", "2026-12-10"):
                self.assertEqual(display_status(state, value, NOW), state)

    def test_timezone_offsets(self):
        self.assertEqual(display_status("active", "2026-12-11T00:00:00+01:00", NOW), "active")

class CommitLookupTests(unittest.TestCase):
    url = "https://api.github.com/repos/example/project"

    def test_empty_repository(self):
        self.assertIsNone(latest_commit_at(lambda url: [], self.url))

    def test_newest_commit_on_feature_branch_and_deduplication(self):
        calls = []
        def get(url):
            calls.append(url)
            path = urlsplit(url).path
            if path.endswith("/branches"):
                return [{"commit": {"sha": sha}} for sha in ("main", "feature", "feature")]
            sha = parse_qs(urlsplit(url).query)["sha"][0]
            date = "2026-12-15T06:00:00Z" if sha == "feature" else "2026-12-01T00:00:00Z"
            return [{"sha": sha, "commit": {"committer": {"date": date}}}]
        self.assertEqual(latest_commit_at(get, self.url), "2026-12-15T06:00:00+00:00")
        self.assertEqual(len(calls), 3)

    def test_paginated_branches(self):
        def get(url):
            params = parse_qs(urlsplit(url).query)
            if urlsplit(url).path.endswith("/branches"):
                return [{"commit": {"sha": "a"}}] * 100 if params["page"] == ["1"] else [{"commit": {"sha": "b"}}]
            sha = params["sha"][0]
            return [{"sha": sha, "commit": {"committer": {"date": "2026-12-15T01:00:00Z" if sha == "b" else "2026-12-09T00:00:00Z"}}}]
        self.assertEqual(latest_commit_at(get, self.url), "2026-12-15T01:00:00+00:00")

    def test_incomplete_lookup_is_not_valid_activity(self):
        def get(url):
            if "/branches?" in url:
                return [{"commit": {"sha": "head"}}]
            return []
        with self.assertRaises(ValueError):
            latest_commit_at(get, self.url)

if __name__ == "__main__":
    unittest.main()
