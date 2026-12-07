# Deliberately simplistic
# Get copilot to;
# - optimize
# - refactor
# - document
# - test

def total_revenue(df):
    total = 0

    for i in df.index:
        if df.loc[i, "status"] == "Won":
            total += df.loc[i, "revenue"]

    return total


def average_deal_size(df):
    won = df[df["status"] == "Won"]

    return won["revenue"].mean()