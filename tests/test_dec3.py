import unittest
import pipeline as p
class PerClass(unittest.TestCase):
 def test_hand_confusion_and_undefined_precision(self):
  r=p.scores([0,0,0,1,1],[0,1,0,1,1])['per_class']
  self.assertEqual(r[0],dict(label=0,support=3,predicted_count=2,precision=1,recall=2/3,specificity=1))
  self.assertEqual(r[1],dict(label=1,support=2,predicted_count=3,precision=2/3,recall=1,specificity=2/3))
  r=p.scores([0,1],[0,0])['per_class'];self.assertIsNone(r[1]['precision']);self.assertEqual(r[1]['recall'],0)
