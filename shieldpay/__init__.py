"""ShieldPay: selective-disclosure payment intents (offline prototype).

Commitments hide amount+recipient behind a salted hash; a viewing key
reveals one payment to an auditor without exposing the whole ledger.
Honest boundary: hash commitments only - NOT zero-knowledge, NOT on-chain.
"""
import hashlib, hmac, json, secrets

def _h(*parts): return hashlib.sha256("|".join(map(str,parts)).encode()).hexdigest()

class Ledger:
    def __init__(self): self.entries=[]; self._secrets={}
    def pay(self, payer, payee, amount, memo=""):
        salt=secrets.token_hex(16); pid=_h(payer,payee,amount,salt)[:16]
        commitment=_h("commit",payee,amount,salt)
        self._secrets[pid]={"payee":payee,"amount":amount,"salt":salt,"memo":memo}
        entry={"id":pid,"payer":payer,"commitment":commitment,
               "prev":self.entries[-1]["hash"] if self.entries else "genesis"}
        entry["hash"]=_h(entry["prev"],pid,commitment)
        self.entries.append(entry); return pid
    def public_view(self):
        return [{"id":e["id"],"payer":e["payer"],"commitment":e["commitment"][:16]+"..."} for e in self.entries]
    def viewing_key(self, pid):
        s=self._secrets[pid]; return json.dumps({"id":pid,**s})
    @staticmethod
    def audit(entry, key_json):
        k=json.loads(key_json)
        return hmac.compare_digest(_h("commit",k["payee"],k["amount"],k["salt"]), entry["commitment"])
    def verify_chain(self):
        prev="genesis"
        for e in self.entries:
            if e["prev"]!=prev or e["hash"]!=_h(prev,e["id"],e["commitment"]): return False
            prev=e["hash"]
        return True

def demo():
    led=Ledger()
    a=led.pay("logistics-co","driver-wang",850,"route Wuhan-Hanyang")
    led.pay("logistics-co","driver-li",620,"route Wuhan-Wuchang")
    led.pay("logistics-co","warehouse-3",2400,"monthly rent share")
    print("PUBLIC LEDGER (amounts/recipients hidden):")
    for v in led.public_view(): print(" ",v)
    print("AUDIT one payment with viewing key:")
    print(" ",led.viewing_key(a))
    print(" audit ok:",Ledger.audit(led.entries[0],led.viewing_key(a)))
    print(" wrong amount rejected:",not Ledger.audit(led.entries[0],
          led.viewing_key(a).replace("850","9999")))
    print("chain valid:",led.verify_chain(),"payments:",len(led.entries))

if __name__=="__main__": demo()
