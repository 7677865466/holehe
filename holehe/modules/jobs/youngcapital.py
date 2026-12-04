from holehe.core import *
from holehe.localuseragent import *


async def youngcapital(email, client, out):
    name = "youngcapital"
    domain = "youngcapital.nl"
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
               "Referer": "https://www.youngcapital.nl/"}
    try:
        req = await client.get("https://www.youngcapital.nl/api/v2/candidates/unique_email_check",
                               params={"email": email}, headers=headers)
        present = req.json().get("present")
        if present is True:
            result(False, True)
        elif present is False:
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
