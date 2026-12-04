from holehe.core import *
from holehe.localuseragent import *


async def vegaoo(email, client, out):
    name = "vegaoo"
    domain = "vegaoo.nl"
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
               "Referer": "https://www.vegaoo.nl/"}
    try:
        req = await client.get("https://www.vegaoo.nl/cart/checkemail", params={"email": email}, headers=headers)
        data = req.json()
        if data.get("isEmailFree") is True:
            result(False, False)
        elif data.get("isEmailFree") is False and "al gebruikt" in data.get("popup", ""):
            result(False, True)
        else:
            # invalid/empty address popup
            result(True, False)
    except Exception:
        result(True, False)
