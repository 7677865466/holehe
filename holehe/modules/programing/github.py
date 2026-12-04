from holehe.core import *
from holehe.localuseragent import *


async def github(email, client, out):
    name = "github"
    domain = "github.com"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    headers = {'User-Agent': random.choice(ua["browsers"]["firefox"]),
               'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'}
    try:
        page = await client.get("https://github.com/signup", headers=headers)
        if "captcha-delivery.com" in page.text:
            return result(True, None, {"errorMessage": "blocked by DataDome bot protection"})

        token = re.search(r'<auto-check[^>]*src="/signup_check/email"[\s\S]*?name="authenticity_token" value="([^"]+)"',
                          page.text)
        if not token:
            return result(True, None, {"errorMessage": "signup form token not found"})

        headers['Referer'] = 'https://github.com/signup'
        req = await client.post("https://github.com/signup_check/email",
                                data={"value": email, "authenticity_token": token.group(1)}, headers=headers)
        if "captcha-delivery.com" in req.text or "Your browser did something unexpected." in req.text:
            result(True, None, {"errorMessage": "blocked by bot protection"})
        elif req.status_code == 422:
            result(False, True)
        elif req.status_code == 200:
            result(False, False)
        else:
            result(True, None)
    except Exception:
        result(True, None)
