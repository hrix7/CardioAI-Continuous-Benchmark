import unittest
import pipeline as p
class DistanceRange(unittest.TestCase):
 def test_large_finite_distance_does_not_square_overflow(self):
  model=([0,0],[1,1],[[0,0],[1e200,1e200]])
  self.assertEqual(p.predict(model,[1e200,1e200]),1)
  self.assertEqual(p.predict(model,[0,0]),0)
 def test_nonrepresentable_standardization_and_distances_fail_closed(self):
  for model,x in [(([-1e308,0],[1,1],[[0,0],[1,1]]),[1e308,0]),(([0,0],[1e-308,1],[[0,0],[1,1]]),[1e308,0]),(([0,0],[1,1],[[-1e308,0],[0,0]]),[1e308,0])]:
   with self.assertRaises(ValueError):p.predict(model,x)
