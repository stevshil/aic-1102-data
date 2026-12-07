def total_revenue(df):
    total=0
    for i in df.index:
        if df.loc[i,"status"]=="Won":
            total+=df.loc[i,"revenue"]
    return total

def average_deal_size(df):
    return df[df["status"]=="Won"]["revenue"].mean()
