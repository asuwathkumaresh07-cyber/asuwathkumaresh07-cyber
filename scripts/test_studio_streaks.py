from datetime import date
import unittest
import xml.etree.ElementTree as ET

from studio_streaks import render_streaks


class StudioStreakTests(unittest.TestCase):
    def snapshots(self):
        return [{'provider':p,'username':'user<&>','date':'2027-01-02','fetched_at':'2027-01-02 12:00 UTC',
                 'submissions':{'2026-12-30':1,'2027-01-01':2}} for p in ['GITHUB','LEETCODE']]

    def test_yesterday_keeps_streak_alive_and_latest_snapshot_is_current(self):
        root=ET.fromstring(render_streaks(self.snapshots(),date(2027,1,2)))
        text=' '.join(root.itertext())
        self.assertEqual(text.count('CURRENT STREAK'),2)
        self.assertNotIn('RECORDED STREAK',text)
        self.assertIn('2 active days  /  3 contributions',text)

    def test_old_snapshot_never_claims_to_be_current(self):
        root=ET.fromstring(render_streaks(self.snapshots(),date(2027,1,3)))
        text=' '.join(root.itertext())
        self.assertEqual(text.count('RECORDED STREAK'),2)
        self.assertNotIn('CURRENT STREAK',text)
        self.assertEqual(text.count('LAST VERIFIED'),2)

    def test_mobile_and_reduced_motion_are_complete(self):
        ns={'s':'http://www.w3.org/2000/svg'}
        root=ET.fromstring(render_streaks(self.snapshots(),date(2027,1,2),mobile=True,animated=False))
        self.assertEqual(root.attrib['viewBox'],'0 0 760 960')
        self.assertFalse(root.findall('.//s:animate',ns))
        self.assertIn('user<&>',' '.join(root.itertext()))


if __name__=='__main__':
    unittest.main()
