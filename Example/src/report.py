from metrics import total_revenue


def build_summary(df):

    summary = {}

    summary["revenue"] = total_revenue(df)

    summary["win_rate"] = (
        len(df[df["status"] == "Won"])
        / len(df)
    )

    return summary
