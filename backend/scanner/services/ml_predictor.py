def predict_scam_probability(text_signals: dict, url_signals: dict) -> float:
    score = 0.0
    if text_signals.get('has_fee_mention'): score += 0.35
    if text_signals.get('has_urgency_language'): score += 0.25
    if text_signals.get('has_guarantee_language'): score += 0.15
    if url_signals.get('domain_age_days', 9999) < 30: score += 0.2
    if not url_signals.get('has_ssl', True): score += 0.15
    return min(score, 0.99)
