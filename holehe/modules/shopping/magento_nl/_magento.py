from holehe.core import *
from holehe.localuseragent import *


async def magento_check(name, domain, base, canary, email, client, out):
    """Magento 2's checkout asks POST /rest/V1/customers/isEmailAvailable before
    offering a login; it answers true (no account) or false (account exists).
    Shops can switch that to always-true, so first confirm with a canary address
    known to be registered there."""
    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": "other", "frequent_rate_limit": False,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    headers = {"User-Agent": random.choice(ua["browsers"]["firefox"]),
               "Accept": "application/json", "Content-Type": "application/json"}
    url = base + "/rest/V1/customers/isEmailAvailable"
    try:
        check = await client.post(url, json={"customerEmail": canary, "websiteId": None}, headers=headers)
        if check.text.strip() != "false":
            return result(True, False, {"errorMessage": "shop no longer reveals registered emails"})
        req = await client.post(url, json={"customerEmail": email, "websiteId": None}, headers=headers)
        answer = req.text.strip()
        if answer == "false":
            result(False, True)
        elif answer == "true":
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
