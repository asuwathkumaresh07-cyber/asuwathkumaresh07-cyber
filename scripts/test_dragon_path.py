from datetime import date,timedelta
import json
from pathlib import Path
import random
import unittest
from dragon_path import plan_dragon


class DragonPathTests(unittest.TestCase):
    def validate(self,plan):
        seen=set();last_eaten=0;foods={f['date'] for f in plan['foods']}
        for i,frame in enumerate(plan['frames']):
            if i:
                a=plan['frames'][i-1]['head'];b=frame['head']
                self.assertEqual(abs(a[0]-b[0])+abs(a[1]-b[1]),1)
            self.assertEqual(len({tuple(p) for p in frame['body']}),len(frame['body']))
            self.assertAlmostEqual(frame['length'],3+frame['eaten']*.22)
            self.assertEqual(frame['eaten']-last_eaten,1 if frame['ate'] else 0)
            if frame['ate']:
                self.assertIn(frame['ate'],foods);self.assertNotIn(frame['ate'],seen);seen.add(frame['ate'])
            last_eaten=frame['eaten']
        self.assertEqual(seen,foods)

    def test_sparse_food_does_not_sweep_the_board(self):
        today=date(2026,12,11)
        counts={str(today-timedelta(days=i)):1 for i in [0,1,3,10,13]}
        plan=plan_dragon(counts,today);self.validate(plan)
        visited={tuple(f['head']) for f in plan['frames']}
        self.assertLess(len(visited),plan['columns']*7//2)

    def test_real_public_calendars(self):
        for file in (Path(__file__).resolve().parents[1]/'assets/aot/live').glob('*.json'):
            data=json.loads(file.read_text(encoding='utf-8'))
            self.validate(plan_dragon(data['submissions'],date.fromisoformat(data['date'])))

    def test_random_clusters_and_empty_calendar(self):
        today=date(2026,12,11);rng=random.Random(77)
        for total in [0,1,15,60,120,250]:
            counts={str(today-timedelta(days=i)):rng.randint(1,10) for i in rng.sample(range(365),total)}
            self.validate(plan_dragon(counts,today))


if __name__=='__main__':unittest.main()
