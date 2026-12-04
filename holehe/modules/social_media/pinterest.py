from holehe.core import *
from holehe.localuseragent import *


async def pinterest(email, client, out):
    name = "pinterest"
    domain = "pinterest.com"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": None})

    user_agent = random.choice(ua["browsers"]["firefox"])
    try:
        home = await client.get("https://www.pinterest.com/", headers={"User-Agent": user_agent})
        csrf = home.cookies.get("csrftoken") or client.cookies.get("csrftoken", domain=".pinterest.com")
        if not csrf:
            return result(True, False)

        # The signup form asks /v3/register/exists/ through the web app's ApiResource proxy.
        req = await client.get(
            "https://www.pinterest.com/resource/ApiResource/get/",
            headers={
                "User-Agent": user_agent,
                "Accept": "application/json, text/javascript, */*, q=0.01",
                "X-Requested-With": "XMLHttpRequest",
                "X-CSRFToken": csrf,
                "X-Pinterest-PWS-Handler": "www/index.js",
                "Referer": "https://www.pinterest.com/",
            },
            cookies={"csrftoken": csrf},
            params={
                "source_url": "/",
                "data": json.dumps({"options": {"url": "/v3/register/exists/", "data": {"email": email}},
                                    "context": {}}),
            })
        data = req.json()["resource_response"]
        if data.get("endpoint_name") != "v3_if_user_exists" or not isinstance(data.get("data"), bool):
            return result(True, False)
        result(False, data["data"])
    except Exception:
        result(True, False)
