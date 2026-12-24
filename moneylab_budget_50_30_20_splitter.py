def targets(income): return {"Needs (50%)":income*0.50,"Wants (30%)":income*0.30,"Savings (20%)":income*0.20}
def compare(income, actual):
    t=targets(income)
    return {k:(t[k], actual.get(k,0), actual.get(k,0)-t[k]) for k in t}
def main():
    income=80000
    actual={"Needs (50%)":43000,"Wants (30%)":26000,"Savings (20%)":11000}
    for k,(target,spent,diff) in compare(income,actual).items():
        flag="over" if diff>0 and "Savings" not in k else ("short" if diff<0 and "Savings" in k else "ok")
        print(f"{k:14} target Rs {target:,.0f}  actual Rs {spent:,}  diff Rs {diff:+,.0f}  [{flag}]")
    print(f"Savings rate: {actual['Savings (20%)']/income*100:.1f}%")
    assert sum(targets(100000).values())==100000
    assert targets(80000)["Savings (20%)"]==16000
if __name__=="__main__": main()
