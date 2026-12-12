import unittest
from project_status import display_status

class ProjectStatusTests(unittest.TestCase):
    def test_exactly_two_days_is_active(self):
        self.assertEqual(display_status("active","2026-12-10T23:00:00Z","2026-12-12T23:00:00Z"),"active")
    def test_more_than_two_days(self):
        self.assertEqual(display_status("active","2026-12-10T22:59:59Z","2026-12-12T23:00:00Z"),"analysing")
    def test_resumed_activity(self):
        self.assertEqual(display_status("active","2026-12-12T20:00:00Z","2026-12-12T23:00:00Z"),"active")
    def test_terminal_and_planned_states_never_change(self):
        for state in ("completed","closed","planned","documented","academic"):
            self.assertEqual(display_status(state,"2026-01-01T00:00:00Z","2026-12-12T23:00:00Z"),state)
    def test_unknown_invalid_or_future_activity(self):
        for value in (None,"invalid","2026-12-13T00:00:00Z","2026-12-10"):
            self.assertEqual(display_status("active",value,"2026-12-12T23:00:00Z"),"active")
    def test_timezone_offsets(self):
        self.assertEqual(display_status("active","2026-12-10T23:00:00+01:00","2026-12-12T22:00:00Z"),"active")

if __name__=="__main__":
    unittest.main()
