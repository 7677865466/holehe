from holehe.core import *
from holehe.localuseragent import *


async def ekoplaza(email, client, out):
    name = "ekoplaza"
    domain = "ekoplaza.nl"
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
               "Referer": "https://www.ekoplaza.nl/"}
    try:
        req = await client.get("https://www.ekoplaza.nl/api/aspos/authentication/checkIfEmailExists",
                               params={"email": email}, headers=headers)
        data = req.json()
        if data.get("ReasonCode") == "EmailExists" or data.get("Data") is True:
            result(False, True)
        elif data.get("Success") is True and data.get("Data") is False:
            result(False, False)
        else:
            result(True, False, {"errorMessage": data.get("Message")} if data.get("Message") else None)
    except Exception:
        result(True, False)
