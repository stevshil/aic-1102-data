from metrics import total_revenue

def build_summary(df):
    return {"revenue": total_revenue(df), "win_rate": len(df[df["status"]=="Won"])/len(df)}
