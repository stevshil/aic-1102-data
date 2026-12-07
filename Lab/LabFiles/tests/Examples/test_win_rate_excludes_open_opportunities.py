def test_win_rate_excludes_open_opportunities():

    df = pd.DataFrame([
        {"status": "Won"},
        {"status": "Won"},
        {"status": "Lost"},
        {"status": "Open"},
        {"status": "Open"},
    ])

    assert win_rate(df) == 2 / 3

# Business rule
# Won / (Won + Lost)
# Implementation typically returns:
# 2/5 which is wrong