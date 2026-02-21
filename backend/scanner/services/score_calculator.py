def calculate_trust_score(url_signals: dict, text_signals: dict, ml_score: float):
    score = 100
    if url_signals:
        age = url_signals.get('domain_age_days', 9999)
        if age < 30: score -= 20
        elif age < 180: score -= 10
        if not url_signals.get('has_ssl', False): score -= 10
        if url_signals.get('safe_browsing_flagged', False): score -= 20
    if text_signals.get('has_fee_mention'): score -= 5
    if text_signals.get('has_urgency_language'): score -= 3
    if text_signals.get('has_guarantee_language'): score -= 2
    score -= int(ml_score * 40)
    score = max(0, min(100, score))
    if score <= 30: verdict = 'dangerous'
    elif score <= 60: verdict = 'suspicious'
    else: verdict = 'safe'
    return score, verdict
