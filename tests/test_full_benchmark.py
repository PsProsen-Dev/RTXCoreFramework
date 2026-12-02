import unittest
from unittest.mock import patch
from evals.full_benchmark import grade, collect
from runtime.vision import ProviderError
TASK={'id':'V-test','prompt':'Test','pass_condition':'Report evidence'}
class Fake:
    def __init__(self, text): self.text=text
    def __call__(self,*args):return {'text':self.text}
class BenchmarkTests(unittest.TestCase):
    def test_valid_quote(self):
        r=grade(Fake('{"pass":true,"quote":"evidence","reason":"present"}'),TASK,'here is evidence')
        self.assertEqual(r['status'],'provisional_judgment')
    def test_hallucinated_quote(self):
        r=grade(Fake('{"pass":true,"quote":"not here","reason":"present"}'),TASK,'here is evidence')
        self.assertEqual(r['status'],'needs_human_review')
    def test_blocked_not_scored(self):
        with patch('evals.full_benchmark.Provider',side_effect=ProviderError('HTTP 403')):
            r=collect([TASK],'model','https://example.test',None,2)
        self.assertEqual([x['status'] for x in r],['blocked','blocked']);self.assertNotIn('response',r[0])
    def test_distinct_judge(self):
        with self.assertRaises(ValueError):collect([TASK],'same','https://example.test',None,1,'same')
if __name__=='__main__':unittest.main()
