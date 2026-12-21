import pandas as pd
import sqlite3



def load_data():
    conn=sqlite3.connect("D:\\Mission JAN\\Churn Analysis\\RAW Data\\customer_churn.db")
    cur=conn.cursor()

    cur.execute('select * from db_customer;')
    customer_data=cur.fetchall()
    customer_df=pd.DataFrame(customer_data,columns=["customerid","name","country","state","gender","dob","interests","pincode"])
#cleaning of this table:
    customer_df.rename(columns={'name':'customer_name'},inplace=True)
    customer_df.drop(columns=['interests','pincode'],inplace=True)

    customer_df['dob']=pd.to_datetime(customer_df['dob'])
    customer_df['gender']=customer_df['gender'].replace({'Men':'Male','Women':'Female'})


    customer_df.iloc[5]=customer_df.iloc[5].fillna("India")
    customer_df.iloc[8]=customer_df.iloc[8].fillna("Nepal")
    customer_df.iloc[12]=customer_df.iloc[12].fillna("India")
    

    
    


    cur.execute('select * from db_subscription;')
    subscription_data=cur.fetchall()
    subscription_df=pd.DataFrame(subscription_data,columns=["customerid","subscription_start_date","subscription_type","renewal_date","plan_type","contract_type","cancellation_date","cancellation_reason","monthly_charges","cltv","churn_score"])
#cleaning:
    subscription_df["cancellation_date"]=pd.to_datetime(subscription_df["cancellation_date"])
    subscription_df["renewal_date"]=pd.to_datetime(subscription_df["renewal_date"])
    subscription_df["subscription_start_date"]=pd.to_datetime(subscription_df["subscription_start_date"])
    

    
    cur.execute('select * from db_support;')
    support_data=cur.fetchall()
    support_df=pd.DataFrame(support_data,columns=["customerid","complaint_date","escalations","csat_score","col_1","comment"])
#cleaning
    support_df.drop(columns=["col_1",'comment'],inplace=True)
    support_df["complaint_date"]=pd.to_datetime(support_df['complaint_date'])

    


    conn.close()
    return customer_df,subscription_df,support_df
    




    
    


