import re

URGENCY = ['limited', 'hurry', 'last date', 'now', 'immediately', 'apply now']
GUARANTEE = ['guaranteed', '100%', 'confirmed', 'selected']


def analyze_text(text: str) -> dict:
    lower = text.lower()
    fee = bool(re.search(r'(fee|payment|deposit|₹|rs\.?\s*\d+)', lower))
    urgency = any(w in lower for w in URGENCY)
    guarantee = any(w in lower for w in GUARANTEE)
    return {
        'has_fee_mention': fee,
        'has_urgency_language': urgency,
        'has_guarantee_language': guarantee,
        'text_length': len(text),
        'exclamation_count': text.count('!'),
    }
