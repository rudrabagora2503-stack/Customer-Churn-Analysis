from cleaning import final_dt
import numpy as np



def feature_eng():
    df=final_dt()


    #churn score encoding
    conditions=[
        (df['churn_score']<50),
        (df['churn_score']>=50) & (df['churn_score']<70),
        (df['churn_score']>=70)
        ]
    choices=['low','medium','high']
    #churn
    df['churn_risk']=np.select(conditions,choices,default='unknown')
    df['escalations']=np.where(df['escalations']=='Y',1,0)
    
    return df
def export_data():
        feature_eng().to_csv('exported_churn_data.csv',index=False)
        print('Data exported!!')
