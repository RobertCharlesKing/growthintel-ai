from pathlib import Path
import pandas as pd
import streamlit as st
from engine import ratio, forecast
st.set_page_config(page_title='GrowthIntel AI',page_icon='📈',layout='wide')
st.title('GrowthIntel AI')
st.caption('Revenue growth intelligence | v0.1 · Rule-based analysis')
fields=['spend','leads','mqls','sqls','opportunities','customers','pipeline','revenue']
upload=st.sidebar.file_uploader('Upload aggregated channel CSV',type='csv')
try:
    df=pd.read_csv(upload if upload else Path(__file__).with_name('demo.csv'))
    if not set(['channel']+fields).issubset(df.columns): raise ValueError('Missing required columns. Use the demo CSV as a template.')
    df[fields]=df[fields].apply(pd.to_numeric,errors='raise')
    import numpy as np
    if df.empty or not np.isfinite(df[fields]).all().all() or (df[fields]<0).any().any() or df.channel.isna().any(): raise ValueError('Data must contain named channels and finite nonnegative values.')
except Exception as e:
    st.error(str(e)); st.stop()
st.info('Uploaded aggregate data' if upload else 'Demonstration only — synthetic data')
channels=st.sidebar.multiselect('Channels',df.channel.unique(),default=list(df.channel.unique()))
df=df[df.channel.isin(channels)]
if df.empty: st.warning('Select at least one channel.'); st.stop()
t=df[fields].sum()
def money(v): return 'N/A' if v is None else f'${v:,.0f}'
def multiple(v): return 'N/A' if v is None else f'{v:.2f}x'
a,b,c,d=st.columns(4)
a.metric('Marketing spend',money(t.spend)); b.metric('Pipeline',money(t.pipeline)); c.metric('Closed-won revenue',money(t.revenue)); d.metric('Revenue / spend',multiple(ratio(t.revenue,t.spend)))
a,b,c,d=st.columns(4)
a.metric('MQLs',f'{t.mqls:,.0f}'); b.metric('SQLs',f'{t.sqls:,.0f}'); c.metric('Customers',f'{t.customers:,.0f}'); d.metric('Marketing cost / customer',money(ratio(t.spend,t.customers)))
st.subheader('Conversion funnel')
st.bar_chart(t[['leads','mqls','sqls','opportunities','customers']])
st.subheader('Channel performance')
g=df.groupby('channel')[fields].sum(); g['revenue / spend']=g.revenue.div(g.spend.replace(0,float('nan'))); g['cost / lead']=g.spend.div(g.leads.replace(0,float('nan')))
st.dataframe(g.round(2),use_container_width=True); st.bar_chart(g[['spend','revenue']]); st.download_button('Download channel report',g.to_csv(),'channel_report.csv')
st.subheader('Decision support')
valid=g[g.spend>0].sort_values('revenue / spend',ascending=False)
if len(valid)>1:
    st.write(f'Investigate scaling {valid.index[0]} and review {valid.index[-1]}. Their observed revenue-to-spend ratios are {valid.iloc[0]["revenue / spend"]:.2f}x and {valid.iloc[-1]["revenue / spend"]:.2f}x. Validate attribution, sales-cycle lag and marginal costs before moving budget.')
else: st.write('More comparable channels with positive spend are needed for a recommendation.')
st.subheader('Revenue forecast')
a,b=st.columns(2)
budget=a.number_input('Marketing budget ($)',min_value=0,value=50000,step=1000); cpl=b.number_input('Cost per lead ($)',min_value=1,value=100)
qual=a.slider('Qualification rate (%)',0,100,40); close=b.slider('Qualified lead close rate (%)',0,100,20); deal=a.number_input('Average customer revenue ($)',min_value=0,value=10000)
f=forecast(budget,cpl,qual/100,close/100,deal)
a,b,c=st.columns(3); a.metric('Expected leads',f'{f["leads"]:,.1f}'); b.metric('Expected customers',f'{f["customers"]:,.1f}'); c.metric('Projected revenue',money(f['revenue']))
st.caption('Scenario estimates assume constant acquisition costs and conversion rates. Revenue may occur later. Marketing cost per customer excludes sales and other acquisition costs; revenue/spend is not profit ROI. Use consistent cohorts and attribution definitions. No generative AI or live CRM connection yet.')
