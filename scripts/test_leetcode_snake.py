from datetime import date, timedelta
import unittest
import xml.etree.ElementTree as ET
from leetcode_snake import render, stats


class CalendarTests(unittest.TestCase):
    def test_today_can_be_incomplete(self):
        today = date(2026, 1, 2)
        counts = {'2025-12-30': 2, '2025-12-31': 3, '2026-01-01': 1}
        self.assertEqual(stats(counts, today), (3, 3, 3, 6))

    def test_break_in_streak(self):
        self.assertEqual(stats({'2026-01-01': 9}, date(2026, 1, 4)), (0, 1, 1, 9))

    def test_window_and_current_streak_are_distinct(self):
        today = date(2026, 12, 9)
        counts = {(today - timedelta(days=i)).isoformat(): 1 for i in range(400)}
        self.assertEqual(stats(counts, today), (400, 365, 365, 365))

    def test_empty_and_leap_day_render_valid_svg(self):
        ns = {'s': 'http://www.w3.org/2000/svg'}
        for today in [date(2024, 2, 29), date(2026, 1, 1), date(2026, 12, 31)]:
            for counts in [{}, {today.isoformat(): 2}]:
                root = ET.fromstring(render('A&B', counts, today))
                self.assertIn('A&B', root.find('s:title', ns).text)
                for anim in root.findall('.//s:animate', ns):
                    times = list(map(float, anim.attrib['keyTimes'].split(';')))
                    self.assertEqual(times, sorted(times))
                    self.assertEqual((times[0], times[-1]), (0, 1))
                still = ET.fromstring(render('Whatever077', counts, today, False))
                self.assertFalse(still.findall('.//s:animate', ns))
                self.assertFalse(still.findall('.//s:animateTransform', ns))

    def test_phone_calendar_has_separate_layout_and_synchronized_animation(self):
        ns = {'s': 'http://www.w3.org/2000/svg'}
        root = ET.fromstring(render('Whatever077', {'2026-12-09': 3}, date(2026, 12, 9), mobile=True))
        self.assertEqual(root.attrib['viewBox'], '0 0 700 430')
        self.assertEqual(len(root.findall('.//s:animateTransform', ns)), 10)
        for anim in root.findall('.//s:animateTransform', ns):
            self.assertEqual(len(anim.attrib['keyTimes'].split(';')), len(anim.attrib['values'].split(';')))


if __name__ == '__main__':
    unittest.main()
