from holehe.core import *
from holehe.localuseragent import *


async def zoover(email, client, out):
    name = "zoover"
    domain = "zoover.nl"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    # The register/login form asks this before showing the next step; it also
    # tells which sign-in methods the account uses (password, google, ...).
    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"]),
               "Accept": "application/json",
               "Origin": "https://www.zoover.nl",
               "Referer": "https://www.zoover.nl/registreren"}
    try:
        req = await client.post("https://www.zoover.nl/api/user/checkEmail", json={"email": email}, headers=headers)
        data = req.json()
        if data.get("exists") is True:
            providers = data.get("providers") or []
            result(False, True, {"providers": ", ".join(providers)} if providers else None)
        elif data.get("exists") is False:
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
