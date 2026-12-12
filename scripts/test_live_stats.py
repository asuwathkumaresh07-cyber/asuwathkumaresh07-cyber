from datetime import date,timedelta
import unittest
import xml.etree.ElementTree as ET
from refresh_live_stats import CalendarParser
from motion_activity import render_activity
from leetcode_snake import stats


class LiveStatsTests(unittest.TestCase):
    def test_public_html_counts_with_zero_and_comma_separators(self):
        parser=CalendarParser()
        for i in range(365):
            day=date(2026,1,1)+timedelta(days=i)
            label='1,234 contributions on January 1st.' if i==0 else 'No contributions on January 2nd.'
            parser.feed(f'<td id="d{i}" data-date="{day}"></td><tool-tip for="d{i}">{label}</tool-tip>')
        result=parser.counts()
        self.assertEqual(result['2026-01-01'],1234)
        self.assertEqual(result['2026-01-02'],0)
        self.assertEqual(len(result),365)

    def test_upstream_markup_change_fails_instead_of_fabricating_zeroes(self):
        parser=CalendarParser();parser.feed('<td id="d" data-date="2026-01-01"></td><tool-tip for="d">Unknown data</tool-tip>')
        with self.assertRaises(ValueError):parser.counts()

    def test_realistic_snake_and_still_alternatives(self):
        day=date(2026,12,9);counts={'2026-12-08':2,'2026-12-09':1}
        ns={'s':'http://www.w3.org/2000/svg'}
        for provider in ['LEETCODE','GITHUB']:
            for mobile in [False,True]:
                svg=render_activity('user',counts,day,stats(counts,day),mobile=mobile,provider=provider)
                root=ET.fromstring(svg)
                self.assertIn(provider,root.find('s:title',ns).text)
                self.assertIsNotNone(root.find('.//s:radialGradient',ns))
                for animation in root.findall('.//s:animateTransform',ns):
                    self.assertEqual(len(animation.attrib['values'].split(';')),len(animation.attrib['keyTimes'].split(';')))
                    self.assertEqual(animation.attrib['values'].split(';')[-1],animation.attrib['values'].split(';')[-2])
                    hold=(1-float(animation.attrib['keyTimes'].split(';')[-2]))*float(animation.attrib['dur'][:-1])
                    self.assertAlmostEqual(hold,3.2,places=4)
                still=ET.fromstring(render_activity('user',counts,day,stats(counts,day),False,mobile=mobile,provider=provider))
                self.assertFalse(still.findall('.//s:animateTransform',ns))


if __name__=='__main__':unittest.main()
