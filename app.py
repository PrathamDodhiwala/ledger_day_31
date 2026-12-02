import streamlit as st
import pandas as pd
from pathlib import Path
from engine import calculate,compare
P=Path(__file__).parent
st.set_page_config(page_title='LEDGER / 31',layout='wide')
st.markdown("""<style>
.block-container{max-width:100%;padding:2rem 3rem 3rem} [data-testid=stSidebar]{background:#e8edf1} [data-testid=stSidebar] button{width:100%;text-align:left} h1,h2,h3{letter-spacing:-.035em} [data-testid=stMetric]{background:#fff;border:1px solid #d6dfe5;border-top:3px solid #173c53;padding:16px;border-radius:4px} [data-testid=stMetricValue]{font-size:1.8rem} .mast{background:#102d40;color:#fff;padding:24px 28px;border-radius:5px;display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.mast small{color:#a9c5d4;letter-spacing:2px}.mast strong{font-size:30px;display:block}.brief{border-left:5px solid #b56c28;background:#fff5e7;padding:18px 22px;margin:12px 0 20px;color:#543817}.brief b{font-size:19px}.section{font-size:11px;letter-spacing:2px;color:#526b7a;border-bottom:1px solid #c9d5de;padding:12px 0;margin-bottom:12px}
</style>""",unsafe_allow_html=True)
st.sidebar.title('LEDGER / 31'); st.sidebar.caption('FINANCIAL INTELLIGENCE • INR LAKH')
pages=['Executive review','Data import','Statements','Ratio intelligence','Scenario lab','Validation']
if 'workspace' not in st.session_state: st.session_state.workspace=pages[0]
for i,name in enumerate(pages):
    if st.sidebar.button(f'{i+1:02d}   {name}',key=name,type='primary' if st.session_state.workspace==name else 'secondary',use_container_width=True): st.session_state.workspace=name; st.rerun()
page=st.session_state.workspace
a=st.sidebar.file_uploader('Annual inputs — sample_data.csv',type='csv'); b=st.sidebar.file_uploader('Opening balances — opening_balances.csv',type='csv')
st.markdown(f'<div class="mast"><div><small>LEDGER / FINANCIAL RESEARCH TERMINAL</small><strong>{page}</strong></div><div><small>PHASE II / 031</small><br>INR · LAKH</div></div>',unsafe_allow_html=True)
try:
    d=pd.read_csv(a if a else P/'data/sample_data.csv'); o=pd.read_csv(b if b else P/'data/opening_balances.csv')
    if page=='Data import':
        st.subheader('Annual input records'); d=st.data_editor(d,num_rows='dynamic'); st.subheader('Opening balances'); o=st.data_editor(o); st.download_button('Download edited annual inputs',d.to_csv(index=False),'sample_data.csv'); st.download_button('Download edited opening balances',o.to_csv(index=False),'opening_balances.csv')
    s,r=calculate(d,o)
except Exception as e:
    st.error(str(e)); st.info('Use the annual inputs and opening balances in their separate upload fields. Clear both uploads to restore the bundled collaborator dataset.'); st.stop()
st.caption('Bundled synthetic manufacturer' if not a and not b else 'User-supplied inputs • verify INR lakh and annual March reporting basis')
y=s.columns[-1]; z=s[y]; checks=s.loc[[i for i in s.index if i.endswith('difference')]]
if (s.loc['Cash']<0).any(): st.warning('Negative projected cash indicates an unfunded financing gap, not a normal cash asset.')
if page=='Executive review':
    import matplotlib.pyplot as plt
    import numpy as np
    first=s.columns[0]
    if len(s.columns)>1 and z['Revenue']>s.loc['Revenue',first] and z['Cash']<s.loc['Cash',first]:
        st.markdown('<div class="brief"><b>Growth is not translating into liquidity.</b><br>Revenue is rising while cash reserves are falling. Review working capital and capital expenditure before committing additional funds.</div>',unsafe_allow_html=True)
    cols=st.columns(4)
    for c,n in zip(cols,['Revenue','PAT','Cash','Free cash flow']):
        delta=z[n]-s.loc[n,first]
        c.metric(n,f'₹{z[n]:,.2f} L',f'{delta:+,.2f} L vs {first}' if len(s.columns)>1 else None)
    def chart(frame,title,unit,bar=False):
        fig,ax=plt.subplots(figsize=(7,3.1),layout='constrained'); fig.patch.set_facecolor('#ffffff'); ax.set_facecolor('#ffffff')
        colors=['#173c53','#b56c28','#25816c','#9b4144']; x=np.arange(len(frame.columns))
        for i,(name,vals) in enumerate(frame.iterrows()):
            if bar: ax.bar(x+(i-(len(frame)-1)/2)*.25,vals,width=.23,label=name,color=colors[i%4])
            else: ax.plot(x,vals,marker='o',linewidth=2.4,label=name,color=colors[i%4])
        ax.set_xticks(x,frame.columns); ax.set_ylabel(unit); ax.set_title(title,loc='left',fontweight='bold',fontsize=12); ax.axhline(0,color='#a8b5bf',lw=.7); ax.grid(axis='y',alpha=.2); ax.set_axisbelow(True); ax.spines[['top','right','left']].set_visible(False); ax.spines['bottom'].set_color('#c9d5de'); ax.legend(loc='best',frameon=False,fontsize=8); st.pyplot(fig); plt.close(fig)
    st.markdown('<div class="section">01 / PERFORMANCE & CASH GENERATION</div>',unsafe_allow_html=True)
    l,h=st.columns([1,1])
    with l: chart(s.loc[['Revenue','COGS']],'Revenue and cost of sales','₹ lakh',True)
    with h: chart(s.loc[['Cash','CFO','Free cash flow']],'Liquidity trajectory','₹ lakh')
    st.markdown('<div class="section">02 / WORKING CAPITAL & PROFITABILITY</div>',unsafe_allow_html=True)
    l,h=st.columns([3,2])
    with l: chart(r.loc[['DSO days','DIO days','DPO days','Cash conversion cycle']],'Cash conversion cycle','Days')
    with h:
        chart(r.loc[['Gross margin','Net margin']]*100,'Margin compression','%',True)
    st.markdown('<div class="section">03 / FINANCIAL SNAPSHOT</div>',unsafe_allow_html=True)
    st.dataframe(s.loc[['Revenue','Gross profit','EBITDA','PAT','Cash','Total assets','Total liabilities','Equity','CFO','Free cash flow']].style.format('{:,.2f}'),use_container_width=True)
elif page=='Statements':
    for tab,frame in zip(st.tabs(['Income statement','Balance sheet','Cash flow']),[s.iloc[:11],s.iloc[11:26],s.iloc[26:44]]):
        with tab: st.dataframe(frame.style.format('{:,.2f}'),use_container_width=True)
    st.subheader('Cash bridge'); st.bar_chart(z.loc[['Opening cash','CFO','CFI','CFF','Closing cash (CF)']])
elif page=='Ratio intelligence':
    st.header('27 financial indicators'); st.dataframe(r.style.format('{:.4f}',na_rep='N/M'),use_container_width=True); metric=st.selectbox('Trend',r.index); st.line_chart(r.loc[metric]); st.caption('Percentages stored as fractions. N/M = nonpositive denominator or unavailable prior period.')
elif page=='Scenario lab':
    st.header('P&L sensitivity — not a cash forecast'); x=d.sort_values('period').iloc[-1]; rows={}
    for n,g,c in [('Downside',-.1,.73),('Base',0,x.cogs/x.revenue if x.revenue else 0),('Upside',.1,.65)]:
        rev=x.revenue*(1+g); pbt=rev*(1-c)-x.opex-x.depreciation-x.interest; rows[n]=[rev,pbt,pbt-max(0,pbt)*.25]
    st.dataframe(pd.DataFrame(rows,index=['Revenue','PBT','PAT'])); st.caption('Illustrative 25% tax; fixed operating costs, depreciation and interest.')
elif page=='Validation':
    st.header('Independent reference comparison'); st.dataframe(checks); st.caption('Reference files are read-only fixtures, not annual inputs.')
    for actual,path,tol in [(s,'data/sample_financial_statements.csv',.01),(r,'validation/expected_ratios.csv',1e-6)]:
        ref=pd.read_csv(P/path,index_col=0); result=compare(actual,ref,tol); st.write(f'{result["pass"].sum()} / {len(result)} matched'); st.dataframe(result); st.download_button('Export '+path,result.to_csv(),Path(path).stem+'_comparison.csv')
if (checks.abs()<=.01).all().all():
    st.download_button('Export calculated statements (internal checks passed)',s.to_csv(),'calculated_statements.csv'); st.download_button('Export ratios',r.to_csv(),'calculated_ratios.csv')
else: st.error('Reconciliation failed; report export blocked.')
