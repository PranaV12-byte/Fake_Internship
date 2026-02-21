from urllib.parse import urlparse
from datetime import datetime, timezone
import ssl, socket

try:
    import whois
except Exception:
    whois = None


def analyze_url(url: str) -> dict:
    parsed = urlparse(url)
    domain = parsed.netloc
    signals = {'domain': domain, 'has_ssl': parsed.scheme == 'https', 'safe_browsing_flagged': False, 'domain_age_days': 0, 'redirects': 0}
    if whois and domain:
        try:
            w = whois.whois(domain)
            created = w.creation_date
            if isinstance(created, list):
                created = created[0]
            if created:
                if not isinstance(created, datetime):
                    created = datetime.fromisoformat(str(created))
                delta = datetime.now(timezone.utc) - created.replace(tzinfo=timezone.utc)
                signals['domain_age_days'] = max(delta.days, 0)
        except Exception:
            pass
    if domain:
        try:
            ctx = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=2) as sock:
                with ctx.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    signals['cert_subject'] = str(cert.get('subject'))
        except Exception:
            signals['has_ssl'] = False
    return signals
