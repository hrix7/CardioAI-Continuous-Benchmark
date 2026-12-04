import unittest
import pipeline as p
class Labels(unittest.TestCase):
 def test_ambiguous_boolean_float_labels_rejected_in_each_vector(self):
  for bad in (True,False,0.0,1.0):
   for truth,pred in [([0,bad],[0,1]),([0,1],[0,bad])]:
    with self.assertRaises(ValueError):p.scores(truth,pred)
  self.assertEqual(p.scores([0,1],[0,1])['accuracy'],1)
