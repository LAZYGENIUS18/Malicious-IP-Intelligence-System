def calculate_score(abuse_data, vt_data):

    score = 0

    if abuse_data:

        confidence = abuse_data["data"]["abuseConfidenceScore"]

        score += confidence

    if vt_data:

        malicious = vt_data["data"]["attributes"]\
        ["last_analysis_stats"]["malicious"]

        score += malicious * 5

    return min(score,100)
