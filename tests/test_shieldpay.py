import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
import unittest
from shieldpay import Ledger
class T(unittest.TestCase):
    def setUp(self):
        self.l=Ledger(); self.a=self.l.pay("co","wang",850); self.l.pay("co","li",620)
    def test_public_hides(self):
        s=str(self.l.public_view()); self.assertNotIn("850",s); self.assertNotIn("wang",s)
    def test_audit(self): self.assertTrue(Ledger.audit(self.l.entries[0],self.l.viewing_key(self.a)))
    def test_tamper(self):
        k=self.l.viewing_key(self.a).replace("850","1")
        self.assertFalse(Ledger.audit(self.l.entries[0],k))
    def test_chain(self): self.assertTrue(self.l.verify_chain())
    def test_chain_tamper(self):
        self.l.entries[0]["commitment"]="0"*64; self.assertFalse(self.l.verify_chain())
if __name__=="__main__": unittest.main()
