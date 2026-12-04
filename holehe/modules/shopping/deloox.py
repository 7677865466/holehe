from holehe.core import *
from holehe.localuseragent import *


async def deloox(email, client, out):
    name = "deloox"
    domain = "deloox.nl"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"]),
               "Accept": "application/json, text/plain, */*",
               "X-Requested-With": "XMLHttpRequest",
               "Referer": "https://www.deloox.nl/"}
    try:
        req = await client.post("https://www.deloox.nl/api/email/check", data={"email": email}, headers=headers)
        data = req.json()
        if data.get("type") != "success" or data.get("hasErrors"):
            result(True, False)
        elif data["data"].get("clientExists") is True:
            result(False, True, {"newsletterOptIn": data["data"].get("opted_in")})
        else:
            result(False, False)
    except Exception:
        result(True, False)
