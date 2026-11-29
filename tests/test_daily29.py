import unittest
import pipeline as p
class PairCounts(unittest.TestCase):
 def test_each_joint_correctness_cell_and_accuracy_identity(self):
  y=[0]*4+[1]*4;a=[0,0,1,1,1,1,0,0];b=[0,1,0,1,1,0,1,0]
  rows=p.paired_correctness_counts(y,a,b)
  for row in rows:
   self.assertEqual(row['subjects'],4)
   self.assertEqual([row[k] for k in ('both_correct','both_wrong','original_only_correct','permuted_only_correct')],[1,1,1,1])
  delta=sum((v['original_only_correct']-v['permuted_only_correct'])/v['subjects'] for v in rows)/2
  self.assertEqual(delta,p.scores(y,a)['balanced_accuracy']-p.scores(y,b)['balanced_accuracy'])
 def test_invalid_pair_vectors(self):
  for args in [([0,1],[0],[0,1]),([0,1],[0,1],[0,2]),([0],[0],[0])]:
   with self.assertRaises(ValueError):p.paired_correctness_counts(*args)
