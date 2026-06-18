import ssl, socket
from datetime import datetime

class SSLChecker:
    def __init__(self, domains): self.domains = domains
    def check(self, domain, port=443):
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.settimeout(5); s.connect((domain, port))
            cert = s.getpeercert()
            exp = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
            return {"domain": domain, "days_left": (exp-datetime.now()).days}
    def expiring(self, days=30): return [d for d in self.domains if self.check(d)["days_left"] < days]
