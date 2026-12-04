from holehe.core import *
from holehe.localuseragent import *


async def flingder(email, client, out):
    name = "flingder"
    domain = "flingder.nl"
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
               "X-Requested-With": "XMLHttpRequest",
               "Referer": "https://flingder.nl/aanmelden"}
    try:
        await client.get("https://flingder.nl/aanmelden", headers=headers)
        req = await client.post("https://flingder.nl/ajax/validate_email", data={"email": email},
                                headers=headers)
        data = req.json()
        if data.get("result") == "TAKEN":
            result(False, True, {"status": data["status"]} if data.get("status") else None)
        elif data.get("result") == "OK":
            result(False, False)
        else:
            # The site first checks that the mailbox looks real and personal;
            # addresses it rejects (role / undeliverable) can't be checked.
            result(True, False, {"errorMessage": data.get("message", "address rejected")})
    except Exception:
        result(True, False)
