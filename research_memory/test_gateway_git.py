import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import gateway_git as io
from gateway import apply, empty, resume

class GitWritebackTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.remote = str(self.root/'remote.git')
        self.env = patch.dict(os.environ, {'GIT_AUTHOR_NAME':'Test','GIT_AUTHOR_EMAIL':'test@example.invalid','GIT_COMMITTER_NAME':'Test','GIT_COMMITTER_EMAIL':'test@example.invalid'})
        self.env.start(); self.addCleanup(self.env.stop)
        io.git(self.root,'init','--bare','--initial-branch=pilot',self.remote)
        seed = self.root/'seed'
        io.git(self.root,'clone',self.remote,str(seed))
        p = seed/io.STATE; p.parent.mkdir(); p.write_text(json.dumps(empty()))
        io.git(seed,'add','--',io.STATE); io.git(seed,'commit','-m','init'); io.git(seed,'push','origin','HEAD:refs/heads/pilot')
    def event(self, key):
        return dict(kind='task',id=key,project='rh',target=key,acceptance='proof or obstruction')
    def state(self):
        return json.loads(io.git(self.remote,'show','pilot:'+io.STATE))
    def test_writeback(self):
        r=io.commit_event(self.remote,'pilot',self.event('one'))
        self.assertEqual(r['state'],self.state()); self.assertEqual(r['attempts'],1)
    def test_conflict_preserves_both(self):
        real_push=io.push
        raced=False
        def concurrent(root,branch):
            nonlocal raced
            if not raced:
                raced=True
                io.commit_event(self.remote,'pilot',self.event('other'))
            return real_push(root,branch)
        with patch.object(io,'push',side_effect=concurrent):
            result=io.commit_event(self.remote,'pilot',self.event('mine'))
        self.assertEqual(result['attempts'],2)
        self.assertEqual(set(self.state()['tasks']),{'other','mine'})
    def test_duplicate_no_second_commit(self):
        io.commit_event(self.remote,'pilot',self.event('one'))
        before=io.git(self.remote,'rev-parse','pilot')
        with self.assertRaises(ValueError): io.commit_event(self.remote,'pilot',self.event('one'))
        self.assertEqual(before,io.git(self.remote,'rev-parse','pilot'))

class RecoveryTest(unittest.TestCase):
    def test_symmetric(self):
        e=dict(kind='submit',id='a',worker='claude',project='rh',claim='Bound fails',evidence='source',next_step='check',public_approved=True)
        s=apply(empty(),e); s=apply(s,dict(e,id='b',claim='BOUND  fails'))
        self.assertEqual(s['inbox']['a']['similar'],['b']); self.assertEqual(s['inbox']['b']['similar'],['a'])
    def test_old_checkpoint(self):
        s=empty()
        for key in ['old','new']:
            s=apply(s,dict(kind='task',id=key,project='rh',target=key,acceptance='proof'))
            s=apply(s,dict(kind='assign',task=key,worker='claude'))
            if key=='old':
                s=apply(s,dict(kind='checkpoint',task=key,worker='claude',result='partial',evidence='source',next_step='next',public_approved=True))
                s=apply(s,dict(kind='release',task=key,done=True,reason='done'))
        self.assertIsNone(resume(s,'claude')['active_checkpoint'])
        self.assertEqual(resume(s,'claude')['latest_checkpoint']['task'],'old')

if __name__=='__main__': unittest.main()
