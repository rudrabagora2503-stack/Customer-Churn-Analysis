from Load import load_data
import pandas as pd
import numpy as np


#churn flag:
customer_df,subscription_df,support_df=load_data()
subscription_df['churn_flag']=np.where(subscription_df['cancellation_date'].notna(),1,0)

#deletion of duplicate records from support table
support_df['complaint_count']=support_df.groupby('customerid')['customerid'].transform('count')
support_df=support_df.sort_values('complaint_date').drop_duplicates('customerid',keep='last')
support_df=support_df.sort_values('customerid')

#merge the dataframes
def final_dt():
    df=(subscription_df
        .merge(customer_df,on='customerid',how='left')
        .merge(support_df,on='customerid',how='left')
        )
    return df

def export_data():
    final_dt().to_csv('exported_churn_data.csv',index=False)
    print('Data exported!!')
