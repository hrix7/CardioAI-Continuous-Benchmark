import unittest
import pipeline as p
class Domain(unittest.TestCase):
 def test_cv_overflow_and_tie(self):
  for means,x in [([-1e308,-1e308],[1e308,0]),([False,1],[0,0]),([0,1],['0',0])]:
   with self.assertRaises(ValueError):p.predict_cv_baseline(means,x)
  self.assertEqual(p.predict_cv_baseline([0,2],[1,999]),0)
  self.assertEqual(p.predict_cv_baseline([0,2],[1.5,999]),1)
