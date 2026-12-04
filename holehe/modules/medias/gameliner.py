from holehe.core import *
from holehe.localuseragent import *


async def gameliner(email, client, out):
    name = "gameliner"
    domain = "gameliner.nl"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": None})

    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"]),
               "X-Requested-With": "XMLHttpRequest",
               "Referer": "https://gameliner.nl/"}
    try:
        req = await client.post("https://gameliner.nl/ajax/emailcheck.php", data={"email": email},
                                headers=headers)
        data = req.json()
        if data.get("success") == 1:
            result(False, False)
        elif any("al gebruikt" in e.get("message", "") for e in data.get("fielderrors", [])):
            result(False, True)
        else:
            result(True, False)
    except Exception:
        result(True, False)
