from feature_eng import feature_eng
import pandas as pd
import numpy as np

# loading of data
df=feature_eng()

# analysis:
def analysis(df):
#1. churn rate:
    churn_rate=df['churn_flag'].mean()*100
    churn_rate=churn_rate.__round__(2)




#2. retention rate:
    retention_rate=100-churn_rate

#3.churn by plan type:
    churn_by_plan=df.groupby('plan_type')['churn_flag'].mean().mul(100).round(2)

#4a. churn by state + count of user
    churn_by_state=df.groupby('state')['churn_flag'].mean().mul(100).round(2)
    churn_by_state_count=df.groupby('state')['churn_flag'].count()



#4b. churn by subscription type + count of user
    churn_by_subscription_type=df.groupby('subscription_type')['churn_flag'].mean().round(2)*100
    churn_by_subscription_count=df.groupby('subscription_type')['churn_flag'].count()


#5. average revenue per user
    avg_revenue_per_user=df['monthly_charges'].mean().__round__(2)


#6. avg. customer tenure
    today=pd.Timestamp.today()
    df['tenure_days']=np.where(

        df['cancellation_date'].notna(),
        (df['cancellation_date']-df['subscription_start_date']).dt.days,
        (today-df['subscription_start_date']).dt.days
    )
    avg_tenure_days=df['tenure_days'].mean().__round__(0)


#7. revenue at risk:
    revenue_lost=df.loc[df['churn_flag']==1,'monthly_charges'].sum()

#8. escalation rate:

    escalation_rate=(df['escalations']==1).mean().__round__(2)*100

#9. avg. complaint per user.

    avg_complaint_per_user=df['complaint_count'].sum()/df['customerid'].nunique()


#10 correlation, escalation vs churn
    
    corr_df=df[['escalations','churn_flag']].dropna()
    corr=corr_df['escalations'].corr(corr_df['churn_flag'])


#11. churn risk:

    

    analysis_dict={
        'churn_rate':churn_rate,
        'retention_rate':retention_rate,
        'churn_by_plan':churn_by_plan,
        'churn_by_state':churn_by_state,
        'churn_by_subscription_type':churn_by_subscription_type,
        'ARPU':avg_revenue_per_user,
        'avg_customer_tenure':avg_tenure_days,
        'revenue_lost':revenue_lost,
        'escalation_rate':escalation_rate,
        'avg_complaint_per_user':avg_complaint_per_user,
        'correlation':corr
    }
    
    return analysis_dict
print("Total customers:", df['customerid'].nunique())

print("\nCustomer count by plan:")
print(df.groupby('plan_type')['customerid'].nunique())

print("\nCustomer count by subscription type:")
print(df.groupby('subscription_type')['customerid'].nunique())

print("\nCustomer count by state:")
print(df.groupby('state')['customerid'].nunique())
print(df[['customerid', 'churn_flag', 'churn_score',
          'escalations', 'complaint_count']].to_string(index=False))


















