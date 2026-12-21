from analysis import analysis
import matplotlib.pyplot as plt
import seaborn as sns
from analysis import df
import pandas as pd
import numpy as np
df_visual=df.copy()

#1. monthly churn trend:
df_visual['cancellation_month']=df_visual['cancellation_date'].dt.to_period('M')
churn_trend=df_visual[df_visual['churn_flag']==1].groupby('cancellation_month').size()

# plt.plot(churn_trend.index.astype('str'),churn_trend.values,marker='o',color='green',linestyle='dashed')
# plt.title('monthly churn trend')
# plt.xlabel('Month')
# plt.ylabel('customer churned')
# plt.show()!!!

#2. churn by plan type:
# churn_by_plan=df_visual.groupby('plan_type')['churn_flag'].mean()
# colors=plt.cm.Set2(np.linspace(0,1,len(churn_by_plan.index)))
# plt.bar(churn_by_plan.index.astype('str'),churn_by_plan.values,color=colors)
# plt.title('churn by plan type')
# plt.xlabel('plans')
# plt.ylabel('customer churned')
# plt.show()


#3. churn by state
# churn_by_state=df_visual.groupby('state')['churn_flag'].mean()
# colors=plt.cm.Set2(np.linspace(0,1,len(churn_by_state.index)))
# plt.bar(churn_by_state.index,churn_by_state.values,color=colors)
# plt.title('churn by state')
# plt.figure(figsize=(12,6))
# plt.xlabel('states')
# plt.ylabel('customer churned')
# plt.show()


# seaborn:
#1. heat map (correlation)
# encoding of string datatype to numeric:

df_encoded=df_visual[['plan_type','churn_flag','escalations','contract_type','churn_score','churn_risk']]
order_mapping={
    "plan_type":['Basic','Standard','Premium'],
    'contract_type':['Monthly','Annual'],
    'churn_risk':['low','medium','high']
}


for col,order in order_mapping.items():
    df_encoded[col]=pd.Categorical(df_encoded[col].astype('category'),categories=order,ordered=True).codes

# # heatmap:
# sns.heatmap(df_encoded.corr(),annot=True)
# #plt.figure(figsize=(12,12))
# plt.show()

# 2. pairplot
#sns.pairplot(df_encoded)

#3. catplot/ face grid plot:
# sns.catplot(data=df_visual,
#     x='plan_type',
#     y='monthly_charges',
#     hue='gender',
#     col='churn_risk'
# )
# plt.show()

print(pd.pivot_table(
    df_visual,
    index='plan_type',
    values=['monthly_charges','customerid','churn_flag'],
    aggfunc={
        'monthly_charges':'sum',
        'customerid':'nunique',
        'churn_flag':'mean'
    }
))
