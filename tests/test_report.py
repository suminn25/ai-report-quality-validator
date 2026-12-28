import unittest
from demo import aggregate, audit


class ReportTests(unittest.TestCase):
    def test_rounding(self):
        data = [(str(i),'positive' if i==0 else 'neutral') for i in range(16)]
        self.assertEqual(aggregate(data)['positive_pct'],6.3)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            aggregate([('a','positive'),('a','neutral')])

    def test_empty(self):
        with self.assertRaises(ValueError):
            aggregate([])

    def test_missing(self):
        self.assertEqual(next(audit({'total':0},{}))[-1],'missing')

    def test_bool(self):
        self.assertEqual(next(audit({'total':1},{'total':True}))[-1],'invalid')

    def test_swapped(self):
        a = {'positive':60,'neutral':40}
        b = {'positive':50,'neutral':50}
        self.assertEqual([r[-1] for r in audit(a,b)],['mismatch']*2)
