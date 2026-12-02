import pandas as pd
import numpy as np
FIELDS='revenue cogs opex depreciation interest tax ar inventory ap capex short_debt long_debt dividend equity_issue'.split()
ACCOUNTS='cash ar inventory ppe ap short_debt long_debt capital re'.split()
def calculate(data,opening):
    if set(data.columns)!=set(['period']+FIELDS): raise ValueError('Annual inputs must contain period and '+', '.join(FIELDS))
    if set(opening.columns)!={'account','amount_inr_lakh'} or sorted(opening.account)!=sorted(ACCOUNTS): raise ValueError('Opening balances must contain exactly the nine required accounts.')
    data=data.copy(); opening=opening.copy()
    data[FIELDS]=data[FIELDS].apply(pd.to_numeric,errors='raise'); opening.amount_inr_lakh=pd.to_numeric(opening.amount_inr_lakh,errors='raise')
    if data.empty or not np.isfinite(data[FIELDS]).all().all() or (data[FIELDS]<0).any().any() or not np.isfinite(opening.amount_inr_lakh).all(): raise ValueError('Inputs must be finite and nonnegative except retained earnings.')
    if not data.period.astype(str).str.fullmatch(r'FY\d{4}').all(): raise ValueError('Use FYyyyy periods.')
    data=data.sort_values('period'); years=data.period.str[2:].astype(int).tolist()
    if years!=list(range(years[0],years[0]+len(years))): raise ValueError('Periods must be unique and consecutive.')
    p=opening.set_index('account').amount_inr_lakh.to_dict()
    if any(p[k]<0 for k in ACCOUNTS if k!='re'): raise ValueError('Negative opening account.')
    def assets(x): return x['cash']+x['ar']+x['inventory']+x['ppe']
    def equity(x): return x['capital']+x['re']
    def cl(x): return x['ap']+x['short_debt']
    def debt(x): return x['short_debt']+x['long_debt']
    if abs(assets(p)-cl(p)-p['long_debt']-equity(p))>.01: raise ValueError('Opening balance sheet does not reconcile.')
    S={}; R={}; prev=None
    def div(a,b): return a/b if b>0 else np.nan
    for x in data.itertuples(index=False):
        rev=x.revenue; gp=rev-x.cogs; eb=gp-x.opex; ebit=eb-x.depreciation; pbt=ebit-x.interest; pat=pbt-x.tax
        da=p['ar']-x.ar; di=p['inventory']-x.inventory; dp=x.ap-p['ap']; cfo=pat+x.depreciation+da+di+dp+x.interest; cfi=-x.capex; dm=x.short_debt+x.long_debt-debt(p); cff=dm+x.equity_issue-x.dividend-x.interest; change=cfo+cfi+cff; cash=p['cash']+change
        q=dict(cash=cash,ar=x.ar,inventory=x.inventory,ppe=p['ppe']+x.capex-x.depreciation,ap=x.ap,short_debt=x.short_debt,long_debt=x.long_debt,capital=p['capital']+x.equity_issue,re=p['re']+pat-x.dividend)
        ca=cash+x.ar+x.inventory; a=assets(q); eq=equity(q); li=cl(q)+x.long_debt; fcf=cfo-x.capex; purchases=x.cogs-di; direct=rev+da-(purchases-dp)-x.opex-x.tax
        names=['Revenue','COGS','Gross profit','Operating expenses (cash)','EBITDA','Depreciation','EBIT','Interest','PBT','Tax','PAT','Cash','Receivables','Inventory','Current assets','Net PPE','Total assets','Payables','Short-term debt','Current liabilities','Long-term debt','Total liabilities','Share capital','Retained earnings','Equity','Liabilities + equity','Opening cash','PAT (cash bridge)','Depreciation addback','Receivables movement','Inventory movement','Payables movement','Interest addback','CFO','Capex outflow','CFI','Debt movement','Equity issuance','Dividend outflow','Interest paid','CFF','Net cash change','Closing cash (CF)','Free cash flow','BS difference','Cash difference','PPE rollforward difference','Equity rollforward difference']
        S[x.period]=dict(zip(names,[rev,x.cogs,gp,x.opex,eb,x.depreciation,ebit,x.interest,pbt,x.tax,pat,cash,x.ar,x.inventory,ca,q['ppe'],a,x.ap,x.short_debt,cl(q),x.long_debt,li,q['capital'],q['re'],eq,li+eq,p['cash'],pat,x.depreciation,da,di,dp,x.interest,cfo,-x.capex,cfi,dm,x.equity_issue,-x.dividend,-x.interest,cff,change,cash,fcf,a-li-eq,cash-(p['cash']+direct+cfi+cff),q['ppe']-p['ppe']-x.capex+x.depreciation,eq-equity(p)-pat+x.dividend-x.equity_issue]))
        aa=(assets(p)+a)/2; ae=(equity(p)+eq)/2; ar=(p['ar']+x.ar)/2; inv=(p['inventory']+x.inventory)/2; ap=(p['ap']+x.ap)/2; dso=div(365*ar,rev); dio=div(365*inv,x.cogs); dpo=div(365*ap,purchases)
        rn=['Gross margin','EBITDA margin','EBIT margin','Net margin','Current ratio','Quick ratio','Cash ratio','Debt / equity','Debt / assets','Interest coverage','ROA','ROE','Asset turnover','Inventory turnover','Receivable turnover','Payable turnover','DSO days','DIO days','DPO days','Cash conversion cycle','CFO / PAT','CFO margin','FCF margin','Revenue growth','DuPont ROE','ROCE','Net debt / EBITDA']
        R[x.period]=dict(zip(rn,[div(gp,rev),div(eb,rev),div(ebit,rev),div(pat,rev),div(ca,cl(q)),div(cash+x.ar,cl(q)),div(cash,cl(q)),div(debt(q),eq),div(debt(q),a),div(ebit,x.interest),div(pat,aa),div(pat,ae),div(rev,aa),div(x.cogs,inv),div(rev,ar),div(purchases,ap),dso,dio,dpo,dso+dio-dpo,div(cfo,pat),div(cfo,rev),div(fcf,rev),div(rev,prev)-1 if prev is not None else np.nan,div(pat,rev)*div(rev,aa)*div(aa,ae),div(ebit,(assets(p)-cl(p)+a-cl(q))/2),div(debt(q)-cash,eb)])); p=q; prev=rev
    return pd.DataFrame(S),pd.DataFrame(R)
def compare(actual,reference,tol):
    a=actual.stack(dropna=False).rename('actual'); b=reference.apply(pd.to_numeric,errors='coerce').stack(dropna=False).rename('expected'); out=pd.concat([a,b],axis=1); out['difference']=out.actual-out.expected; out['pass']=(out.difference.abs()<=tol)|(out.actual.isna()&out.expected.isna()); return out
