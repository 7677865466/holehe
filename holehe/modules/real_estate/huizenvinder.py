from holehe.core import *
from holehe.localuseragent import *


async def huizenvinder(email, client, out):
    name = "huizenvinder"
    domain = "huizenvinder.nl"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"])}
    try:
        # /login sets Django's csrftoken cookie; the signup form then asks
        # /account/validate-email whether the address already has an account.
        page = await client.get("https://www.huizenvinder.nl/login", headers=headers)
        csrf = page.cookies.get("csrftoken") or client.cookies.get("csrftoken")
        if not csrf:
            return result(True, False)
        headers.update({"X-CSRFToken": csrf, "X-Requested-With": "XMLHttpRequest",
                        "Referer": "https://www.huizenvinder.nl/login"})
        req = await client.post("https://www.huizenvinder.nl/account/validate-email", data={"email": email},
                                headers=headers, cookies={"csrftoken": csrf})
        data = req.json()
        if data.get("status") == "found":
            result(False, True, {"accountType": data["type"]} if data.get("type") else None)
        elif data.get("status") == "not found":
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
