"""Double-entry bookkeeping: every transaction balances."""
accounts = {}
def post(entries):
    assert sum(d for _,d,_ in entries) == sum(c for _,_,c in entries), "must balance"
    for name, debit, credit in entries:
        accounts[name] = accounts.get(name,0) + debit - credit
post([("Cash",1000,0),("Capital",0,1000)])
post([("Equipment",400,0),("Cash",0,400)])
post([("Cash",250,0),("Revenue",0,250)])
for k,v in accounts.items(): print(k,v)
