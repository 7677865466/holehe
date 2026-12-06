from holehe.core import *
from holehe.localuseragent import *


async def tribalwars(email, client, out):
    name = "tribalwars"
    domain = "tribalwars.nl"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    # The signup form validates each field as you type: email_conflict means
    # the address already has an account (player profiles are public).
    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"]),
               "Accept": "application/json, text/javascript, */*; q=0.01",
               "X-Requested-With": "XMLHttpRequest",
               "Referer": "https://www.tribalwars.nl/"}
    try:
        req = await client.post("https://www.tribalwars.nl/page/register/validate",
                                data={"type": "email", "value": email}, headers=headers)
        data = req.json()
        errors = data.get("errors") or {}
        if data.get("status") == "OK":
            result(False, False)
        elif "email_conflict" in errors:
            result(False, True)
        else:
            # email_blocked / email_invalid_format: the site refuses to check it
            result(True, False, {"errorMessage": next(iter(errors.values()), None)} if errors else None)
    except Exception:
        result(True, False)
