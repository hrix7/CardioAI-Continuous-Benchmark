import unittest,copy
import pipeline as p
class RmssdBaseline(unittest.TestCase):
 def test_training_only_means_decisions_and_tie(self):
  train=[([100,1],0),([200,2],0),([-50,4],1),([-70,5],1)];before=copy.deepcopy(train)
  fitted=p.fit_rmssd_baseline(train);self.assertEqual(fitted,[1.5,4.5]);self.assertEqual(train,before)
  self.assertEqual(p.predict_rmssd_baseline(fitted,[1e5,1]),0);self.assertEqual(p.predict_rmssd_baseline(fitted,[-1e5,5]),1)
  self.assertEqual(p.predict_rmssd_baseline(fitted,[999,3]),0)
 def test_invalid_inputs_fail_closed(self):
  with self.assertRaises(ValueError):p.fit_rmssd_baseline([([1,1],0)])
  for model,x in [([float('nan'),1],[0,1]),([0,1],[True,1]),([-1e308,0],[0,1e308])]:
   with self.assertRaises(ValueError):p.predict_rmssd_baseline(model,x)
