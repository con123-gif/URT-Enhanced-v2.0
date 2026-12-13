import unittest
from gateway import empty, apply, resume

class GatewayTest(unittest.TestCase):
    def setUp(self):
        self.s=apply(empty(),dict(kind='task',id='rh-a',project='rh',target='Check decay',acceptance='Proof or obstruction'))
        self.s=apply(self.s,dict(kind='assign',task='rh-a',worker='claude'))
    def test_recovery(self):
        s=apply(self.s,dict(kind='checkpoint',task='rh-a',worker='claude',result='Incomplete',evidence='source path',next_step='Bound integral',public_approved=True))
        self.assertEqual(resume(s,'claude')['latest_checkpoint']['next_step'],'Bound integral')
        self.assertIsNone(resume(self.s,'claude')['latest_checkpoint'])
    def test_conflicts(self):
        with self.assertRaises(ValueError): apply(self.s,dict(kind='assign',task='rh-a',worker='gemini'))
        with self.assertRaises(ValueError): apply(self.s,dict(kind='task',id='rh-b',project='rh',target='check  decay',acceptance='Test'))
        s=apply(self.s,dict(kind='task',id='rh-b',project='rh',target='Check kernel',acceptance='Test'))
        with self.assertRaises(ValueError): apply(s,dict(kind='assign',task='rh-b',worker='claude'))
    def test_inbox(self):
        e=dict(kind='submit',id='a',worker='claude',project='rh',claim='Bound fails',evidence='calculation',next_step='Check',public_approved=True)
        with self.assertRaises(ValueError): apply(self.s,dict(e,public_approved=False))
        s=apply(self.s,e); s=apply(s,dict(e,id='b',worker='gemini',claim='bound  fails'))
        self.assertEqual(s['inbox']['b']['similar'],['a'])
        s=apply(s,dict(kind='review',id='b',decision='duplicate',reason='Same text, reviewed'))
        self.assertEqual(s['inbox']['b']['review'],'duplicate')
        with self.assertRaises(ValueError): apply(s,dict(kind='review',id='b',decision='accepted_for_followup',reason='retry'))
    def test_release(self):
        s=apply(self.s,dict(kind='release',task='rh-a',done=False,reason='blocked'))
        self.assertEqual(resume(s,'claude')['active_tasks'],{})
        s=apply(s,dict(kind='assign',task='rh-a',worker='gemini'))
        self.assertIn('rh-a',resume(s,'gemini')['active_tasks'])
    def test_wrong_worker(self):
        with self.assertRaises(ValueError): apply(self.s,dict(kind='checkpoint',task='rh-a',worker='gemini',result='x',evidence='x',next_step='x',public_approved=True))

if __name__=='__main__': unittest.main()
