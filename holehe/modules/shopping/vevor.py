from holehe.core import *
from holehe.localuseragent import *


async def vevor(email, client, out):
    name = "vevor"
    domain = "vevor.nl"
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
               "Referer": "https://www.vevor.nl/"}
    try:
        req = await client.get("https://www.vevor.nl/account/check-email-exist",
                               params={"email": email}, headers=headers)
        data = req.json()
        if data.get("status") == 1:
            result(False, True)
        elif data.get("status") == 0 and data.get("data") == "success":
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
