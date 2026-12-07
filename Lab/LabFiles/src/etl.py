import pandas as pd

def load_data():
    customers=pd.read_csv("data/customers.csv")
    opps=pd.read_csv("data/opportunities.csv")
    return customers.merge(opps,on="customer_id")
