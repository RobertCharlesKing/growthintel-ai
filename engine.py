def ratio(a,b):
    return a/b if b else None

def forecast(budget,cpl,qualification,close,deal):
    leads=budget/cpl
    qualified=leads*qualification
    customers=qualified*close
    return dict(leads=leads,qualified=qualified,customers=customers,revenue=customers*deal)
