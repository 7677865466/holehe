from holehe.core import *
from holehe.localuseragent import *


async def soundcloud(email, client, out):
    name = "soundcloud"
    domain = "soundcloud.com"
    method = "register"
    frequent_rate_limit = False

    def result(rate_limit, exists, others=None):
        out.append({"name": name, "domain": domain, "method": method, "frequent_rate_limit": frequent_rate_limit,
                    "rateLimit": rate_limit,
                    "exists": exists,
                    "emailrecovery": None,
                    "phoneNumber": None,
                    "others": others})

    headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'User-Agent': random.choice(ua["browsers"]["firefox"]),
    }
    try:
        # The web client_id lives in one of the page's asset bundles.
        page = await client.get('https://soundcloud.com/', headers=headers)
        client_id = None
        for asset in reversed(re.findall(r'https://a-v2\.sndcdn\.com/assets/[^"]+\.js', page.text)):
            js = await client.get(asset, headers=headers)
            m = re.search(r'client_id[:=]"([A-Za-z0-9]{32})"', js.text)
            if m:
                client_id = m.group(1)
                break
        if not client_id:
            return result(True, False)

        headers.update({'Accept': 'application/json', 'Origin': 'https://soundcloud.com',
                        'Referer': 'https://soundcloud.com/'})
        api = await client.get('https://api-auth.soundcloud.com/web-auth/identifier',
                               params={'q': email, 'client_id': client_id}, headers=headers)
        if 'captcha-delivery.com' in api.text:
            return result(True, False, {"errorMessage": "blocked by DataDome bot protection"})
        status = api.json().get('status')
        if status == 'in_use':
            result(False, True)
        elif status == 'available':
            result(False, False)
        else:
            result(True, False)
    except Exception:
        result(True, False)
