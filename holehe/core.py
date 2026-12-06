from bs4 import BeautifulSoup
from termcolor import colored
import httpx
import trio

from subprocess import Popen, PIPE
import os
from argparse import ArgumentParser
import csv
from datetime import datetime
import time
import importlib
import pkgutil
import hashlib
import re
import sys
import string
import random
import json
from shutil import get_terminal_size

from holehe.localuseragent import ua
from holehe.instruments import TrioProgress
from holehe.defense import RateLimitedException
from holehe.proxy import ClientManager


try:
    import cookielib
except Exception:
    import http.cookiejar as cookielib


DEBUG        = False
EMAIL_FORMAT = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

# Every result row is written with the same columns, whether it comes from a
# successful module or from the exception handler in launch_module().
RESULT_FIELDS = [
    "name", "domain", "method", "frequent_rate_limit",
    "rateLimit", "exists", "emailrecovery", "phoneNumber",
    "others", "error",
]

__version__ = "1.61"

# module name -> domain, used for error rows and --only/--exclude/--list-sites
MODULE_DOMAINS = {'aboutme': 'about.me', 'adobe': 'adobe.com', 'amazon': 'amazon.com', 'anydo': 'any.do', 'archive': 'archive.org', 'armurerieauxerre': 'armurerie-auxerre.com', 'atlassian': 'atlassian.com', 'babeshows': 'babeshows.co.uk', 'badeggsonline': 'badeggsonline.com', 'biosmods': 'bios-mods.com', 'biotechnologyforums': 'biotechnologyforums.com', 'bitmoji': 'bitmoji.com', 'blablacar': 'blablacar.com', 'blackworldforum': 'blackworldforum.com', 'blip': 'blip.fm', 'blitzortung': 'forum.blitzortung.org', 'bluegrassrivals': 'bluegrassrivals.com', 'bodybuilding': 'bodybuilding.com', 'buymeacoffee': 'buymeacoffee.com', 'cambridgemt': 'discussion.cambridge-mt.com', 'caringbridge': 'caringbridge.org', 'chinaphonearena': 'chinaphonearena.com', 'clashfarmer': 'clashfarmer.com', 'codecademy': 'codecademy.com', 'codeigniter': 'forum.codeigniter.com', 'codepen': 'codepen.io', 'coroflot': 'coroflot.com', 'cpaelites': 'cpaelites.com', 'cpahero': 'cpahero.com', 'cracked_to': 'cracked.to', 'crevado': 'crevado.com', 'demonforums': 'demonforums.net', 'devrant': 'devrant.com', 'diigo': 'diigo.com', 'discord': 'discord.com', 'docker': 'docker.com', 'dominosfr': 'dominos.fr', 'ebay': 'ebay.com', 'ello': 'ello.co', 'envato': 'envato.com', 'eventbrite': 'eventbrite.com', 'fanpop': 'fanpop.com', 'firefox': 'firefox.com', 'flickr': 'flickr.com', 'fotka': 'fotka.com', 'freelancer': 'freelancer.com', 'freiberg': 'drachenhort.user.stunet.tu-freiberg.de', 'garmin': 'garmin.com', 'github': 'github.com', 'google': 'google.com', 'gravatar': 'gravatar.com', 'imgur': 'imgur.com', 'instagram': 'instagram.com', 'issuu': 'issuu.com', 'koditv': 'forum.kodi.tv', 'komoot': 'komoot.com', 'laposte': 'laposte.fr', 'lastfm': 'last.fm', 'lastpass': 'lastpass.com', 'mail_ru': 'mail.ru', 'mybb': 'community.mybb.com', 'myspace': 'myspace.com', 'nattyornot': 'nattyornotforum.nattyornot.com', 'naturabuy': 'naturabuy.fr', 'ndemiccreations': 'forum.ndemiccreations.com', 'nextpvr': 'forums.nextpvr.com', 'nike': 'nike.com', 'odnoklassniki': 'ok.ru', 'office365': 'office365.com', 'onlinesequencer': 'onlinesequencer.net', 'parler': 'parler.com', 'patreon': 'patreon.com', 'pinterest': 'pinterest.com', 'plurk': 'plurk.com', 'pornhub': 'pornhub.com', 'protonmail': 'protonmail.ch', 'quora': 'quora.com', 'rambler': 'rambler.ru', 'redtube': 'redtube.com', 'replit': 'replit.com', 'seoclerks': 'seoclerks.com', 'sevencups': '7cups.com', 'smule': 'smule.com', 'snapchat': 'snapchat.com', 'soundcloud': 'soundcloud.com', 'sporcle': 'sporcle.com', 'spotify': 'spotify.com', 'strava': 'strava.com', 'taringa': 'taringa.net', 'teamtreehouse': 'teamtreehouse.com', 'tellonym': 'tellonym.me', 'thecardboard': 'thecardboard.org', 'therianguide': 'forums.therian-guide.com', 'thevapingforum': 'thevapingforum.com', 'tumblr': 'tumblr.com', 'tunefind': 'tunefind.com', 'twitter': 'twitter.com', 'vivino': 'vivino.com', 'voxmedia': 'voxmedia.com', 'vrbo': 'vrbo.com', 'vsco': 'vsco.co', 'wattpad': 'wattpad.com', 'wordpress': 'wordpress.com', 'xnxx': 'xnxx.com', 'xvideos': 'xvideos.com', 'yahoo': 'yahoo.com', 'hubspot': 'hubspot.com', 'pipedrive': 'pipedrive.com', 'insightly': 'insightly.com', 'nutshell': 'nutshell.com', 'zoho': 'zoho.com', 'axonaut': 'axonaut.com', 'amocrm': 'amocrm.com', 'nimble': 'nimble.com', 'nocrm': 'nocrm.io', 'teamleader': 'teamleader.eu', 'odampublishing': 'forum.odampublishing.com', 'raidforums': 'raidforums.com', 'treasureclassifieds': 'forum.treasureclassifieds.com', 'belongesports': 'belongesports.gg', 'osu': 'osu.ppy.sh', 'wykop': 'wykop.pl', 'duolingo': 'duolingo.com', 'facebook': 'facebook.com', 'reddit': 'reddit.com', 'autodropship': 'autods.com', 'lemonde': 'lemonde.fr', 'miro': 'miro.com', 'kamer': 'kamer.nl', 'huizenvinder': 'huizenvinder.nl', 'serieusflirten': 'serieusflirten.nl', 'cu2': 'cu2.nl', 'gameliner': 'gameliner.nl', 'shop_12gobiking': '12gobiking.nl', 'babylux': 'babylux.nl', 'baktotaal': 'baktotaal.nl', 'besled': 'besled.nl', 'boumanonline': 'boumanonline.nl', 'chromeburner': 'chromeburner.nl', 'colaris': 'colaris.nl', 'designstoel4u': 'designstoel4u.nl', 'dieetwebshop': 'dieetwebshop.nl', 'disposablediscounter': 'disposablediscounter.nl', 'fundesign': 'fundesign.nl', 'gigameubel': 'gigameubel.nl', 'gloeilampgoedkoop': 'gloeilampgoedkoop.nl', 'gyzs': 'gyzs.nl', 'haarpro': 'haarpro.nl', 'haarshop': 'haarshop.nl', 'haibu': 'haibu.nl', 'henkterhorst': 'henkterhorst.nl', 'hulpmiddelwereld': 'hulpmiddelwereld.nl', 'hygienepapier': 'hygienepapier.nl', 'intratuin': 'intratuin.nl', 'jachensen': 'jachensen.nl', 'kitxpert': 'kitxpert.nl', 'koffiehenk': 'koffiehenk.nl', 'koffievoordeel': 'koffievoordeel.nl', 'kunststofbouwmateriaal': 'kunststofbouwmateriaal.nl', 'lampenlicht': 'lampenlicht.nl', 'lutz': 'lutz.nl', 'mamaloes': 'mamaloes.nl', 'mistermadame': 'mistermadame.nl', 'nagelinkoop': 'nagelinkoop.nl', 'oliehandel': 'oliehandel.nl', 'openhaardhout_gigant': 'openhaardhout-gigant.nl', 'orientalwebshop': 'orientalwebshop.nl', 'parfumerie': 'parfumerie.nl', 'partydeco': 'partydeco.nl', 'petiteamelie': 'petiteamelie.nl', 'pharmamarket': 'pharmamarket.nl', 'prenatal': 'prenatal.nl', 'raintechshop': 'raintechshop.nl', 'remarkt': 'remarkt.nl', 'skiwebshop': 'skiwebshop.nl', 'snarenshop': 'snarenshop.nl', 'tekno': 'tekno.nl', 'terstal': 'terstal.nl', 'textielstad': 'textielstad.nl', 'toolnation': 'toolnation.nl', 'top1toys': 'top1toys.nl', 'toppy': 'toppy.nl', 'tuinmaximaal': 'tuinmaximaal.nl', 'verfwinkel': 'verfwinkel.nl', 'vivara': 'vivara.nl', 'vogelbeschermingshop': 'vogelbeschermingshop.nl', 'voorkappers': 'voorkappers.nl', 'voormijndier': 'voormijndier.nl', 'weddingdeco': 'weddingdeco.nl', 'wijnbeurs': 'wijnbeurs.nl', 'wijnvoordeel': 'wijnvoordeel.nl', 'workmanstore': 'workmanstore.nl', 'xenos': 'xenos.nl', 'annadiva': 'annadiva.nl', 'begra': 'begra.nl', 'bestrating': 'bestrating.nl', 'btndehaas': 'btndehaas.nl', 'butchery': 'butchery.nl', 'coen_plus': 'coen-plus.nl', 'defeestspecialist': 'defeestspecialist.nl', 'dirckiii': 'dirckiii.nl', 'fysiosupplies': 'fysiosupplies.nl', 'glasdiscount': 'glasdiscount.nl', 'hobo': 'hobo.nl', 'houtenbouwmaterialen': 'houtenbouwmaterialen.nl', 'keessmit': 'keessmit.nl', 'petsplace': 'petsplace.nl', 'portofoonweb': 'portofoonweb.nl', 'sleiderink': 'sleiderink.nl', 'smartphonehoesjes': 'smartphonehoesjes.nl', 'telstarsurf': 'telstarsurf.nl', 'varuvo': 'varuvo.nl', 'weidswonenenslapen': 'weidswonenenslapen.nl', 'youngcapital': 'youngcapital.nl', 'ekoplaza': 'ekoplaza.nl', 'vevor': 'vevor.nl', 'vegaoo': 'vegaoo.nl', 'deloox': 'deloox.nl', 'flingder': 'flingder.nl', 'tribalwars': 'tribalwars.nl', 'zoover': 'zoover.nl'}


# Inactive modules are skipped unless named in --only or --include-inactive is
# given: webshops that work but have no public profile to follow up on.
INACTIVE_PACKAGES = ("holehe.modules.shopping.magento_nl.",)
INACTIVE_MODULES = frozenset({"ekoplaza", "vevor", "vegaoo", "deloox"})


def is_inactive(module_path):
    site = module_path.split(".")[-1]
    return site in INACTIVE_MODULES or module_path.startswith(INACTIVE_PACKAGES)


def import_submodules(package, recursive=True):
    """Get all the holehe submodules"""
    if isinstance(package, str):
        package = importlib.import_module(package)
    results = {}
    for loader, name, is_pkg in pkgutil.walk_packages(package.__path__):
        full_name = package.__name__ + '.' + name
        results[full_name] = importlib.import_module(full_name)
        if recursive and is_pkg:
            results.update(import_submodules(full_name))
    return results


def _split_names(items):
    names = set()
    for item in items or []:
        names.update(x.strip().lower() for x in item.split(",") if x.strip())
    return names


def get_functions(modules, args=None):
    """Transform the modules objects to functions, applying --only/--exclude/-NP."""
    websites = []
    only = _split_names(getattr(args, "only_modules", None)) or None
    exclude = _split_names(getattr(args, "exclude_modules", None))
    include_inactive = getattr(args, "include_inactive", False)
    for module in modules:
        if len(module.split(".")) > 3:
            site = module.split(".")[-1]
            func = modules[module].__dict__.get(site)
            if not func:
                continue
            keys = {site.lower(), MODULE_DOMAINS.get(site, f"{site}.com").lower()}
            if only is not None and not keys & only:
                continue
            if keys & exclude:
                continue
            # explicitly naming an inactive module in --only runs it
            if is_inactive(module) and not include_inactive and not (only and keys & only):
                continue
            if args is not None and getattr(args, "nopasswordrecovery", False) \
                    and site in ("adobe", "mail_ru", "odnoklassniki"):
                continue
            websites.append(func)
    return websites


def list_available_sites(modules):
    """Print all available modules and exit."""
    rows = []
    for path in sorted(modules):
        parts = path.split(".")
        if len(parts) > 3 and modules[path].__dict__.get(parts[-1]):
            rows.append((parts[-1], MODULE_DOMAINS.get(parts[-1], f"{parts[-1]}.com"), parts[2],
                         "inactive" if is_inactive(path) else ""))
    print(f"{'MODULE':<22} {'DOMAIN':<38} {'CATEGORY':<14} STATUS")
    for name, domain, category, status in rows:
        print(f"{name:<22} {domain:<38} {category:<14} {status}")
    inactive = sum(1 for r in rows if r[3])
    print(f"\n{len(rows)} modules ({len(rows) - inactive} active, {inactive} inactive: "
          "run with --include-inactive or name them in --only)")
    sys.exit(0)

def check_update():
    """Check and update holehe if not the last version"""
    try:
        check_version = httpx.get("https://pypi.org/pypi/holehe/json", timeout=5)
        latest = json.loads(check_version.text)["info"]["version"]
    except Exception:
        return
    if latest != __version__:
        if os.name != 'nt':
            p = Popen(["pip3",
                       "install",
                       "--upgrade",
                       "holehe"],
                      stdout=PIPE,
                      stderr=PIPE)
        else:
            p = Popen(["pip",
                       "install",
                       "--upgrade",
                       "holehe"],
                      stdout=PIPE,
                      stderr=PIPE)
        (output, err) = p.communicate()
        p_status = p.wait()
        print("Holehe has just been updated, you can restart it.")
        exit()

def credit():
    """Print Credit"""
    print('Twitter : @palenath')
    print('Github : https://github.com/megadose/holehe')
    print('For BTC Donations : 1FHDM49QfZX6pJmhjLE5tB2K6CaTLMZpXZ')

def is_email(email: str) -> bool:
    """Check if the input is a valid email address

    Keyword Arguments:
    email       -- String to be tested

    Return Value:
    Boolean     -- True if string is an email, False otherwise
    """

    return bool(re.fullmatch(EMAIL_FORMAT, email))

def clear_screen_preserving_history():
    """Scroll the current screen into history before clearing the viewport."""
    lines = max(get_terminal_size().lines, 1)
    print("\n" * lines + "\033[H", end="")

def print_result(data,args,email,start_time,websites):
    def print_color(text,color,args):
        if args.nocolor == False:
            return(colored(text,color))
        else:
            return(text)

    description = print_color("[+] Email used","green",args) + "," + print_color(" [-] Email not used", "magenta",args) + "," + print_color(" [x] Rate limit","yellow",args) + "," + print_color(" [!] Error","red",args)
    if args.noclear==False:
        clear_screen_preserving_history()
    else:
        print("\n")
    print("*" * (len(email) + 6))
    print("   " + email)
    print("*" * (len(email) + 6))

    for results in data:
        if results["rateLimit"] and args.onlyused == False:
            websiteprint = print_color("[x] " + results["domain"], "yellow",args)
            print(websiteprint)
        elif "error" in results.keys() and results["error"] and args.onlyused == False:
            toprint = ""
            if results["others"] is not None and "Message" in str(results["others"].keys()):
                toprint = " Error message: " + results["others"]["errorMessage"]
            websiteprint = print_color("[!] " + results["domain"] + toprint, "red",args)
            print(websiteprint) 
        elif results["exists"] == False and args.onlyused == False:
            websiteprint = print_color("[-] " + results["domain"], "magenta",args)
            print(websiteprint)
        elif results["exists"] == True:
            toprint = ""
            if results["emailrecovery"] is not None:
                toprint += " " + results["emailrecovery"]
            if results["phoneNumber"] is not None:
                toprint += " / " + results["phoneNumber"]
            if results["others"] is not None and "FullName" in str(results["others"].keys()):
                toprint += " / FullName " + results["others"]["FullName"]
            if results["others"] is not None and "Date, time of the creation" in str(results["others"].keys()):
                toprint += " / Date, time of the creation " + results["others"]["Date, time of the creation"]

            websiteprint = print_color("[+] " + results["domain"] + toprint, "green",args)
            print(websiteprint)

    print("\n" + description)
    print(str(len(websites)) + " websites checked in " +
          str(round(time.time() - start_time, 2)) + " seconds")


def export_csv(data, args, email):
    """Export result to csv"""
    if not args.csvoutput:
        return
    if not data:
        exit("No results to export")

    # Fixed column order; append any unexpected keys so nothing is dropped.
    extra = sorted({k for row in data for k in row} - set(RESULT_FIELDS))
    fieldnames = RESULT_FIELDS + extra

    ts = int(datetime.now().timestamp())
    filename = f"holehe_{ts}_{email}_results.csv"

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, restval="", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data)

    exit("All results have been exported to " + filename)


async def launch_module(module, email, client, out, limiter=None):
    async def _run():
        # With --proxy/--proxy-file/--delay, client is a ClientManager that hands
        # out a site-scoped client (proxy rotation, pacing, 429 backoff).
        site_client = await client.create_client() if isinstance(client, ClientManager) else client
        try:
            await module(email, site_client, out)
        except RateLimitedException:
            name = getattr(module, "__name__", str(module))
            out[:] = [r for r in out if r.get("name") != name]
            out.append({"name": name,
                        "domain": MODULE_DOMAINS.get(name, f"{name}.com"),
                        "method": "None",
                        "frequent_rate_limit": True,
                        "rateLimit": True,
                        "exists": False,
                        "emailrecovery": None,
                        "phoneNumber": None,
                        "others": None})
        except Exception:
            name = getattr(module, "__name__", str(module))
            out.append({"name": name,
                        "domain": MODULE_DOMAINS.get(name, f"{name}.com"),
                        "method": "None",
                        "frequent_rate_limit": False,
                        "rateLimit": False,
                        "error": True,
                        "exists": False,
                        "emailrecovery": None,
                        "phoneNumber": None,
                        "others": None})
        finally:
            if site_client is not client:
                await site_client.aclose()
    if limiter is None:
        await _run()
    else:
        async with limiter:
            await _run()

async def run_websites(websites, email, client, concurrency):
    """Run website modules concurrently; return result list."""
    out = []
    if not websites:
        return out
    limiter = trio.CapacityLimiter(max(1, concurrency))
    instrument = TrioProgress(len(websites))
    trio.lowlevel.add_instrument(instrument)
    async with trio.open_nursery() as nursery:
        for website in websites:
            nursery.start_soon(launch_module, website, email, client, out, limiter)
    trio.lowlevel.remove_instrument(instrument)
    return out


def merge_results(previous, refreshed):
    """Replace previous entries with refreshed ones when names match."""
    by_name = {r["name"]: r for r in previous}
    for r in refreshed:
        by_name[r["name"]] = r
    return sorted(by_name.values(), key=lambda i: i["name"])


def modules_for_names(websites, names):
    wanted = set(names)
    return [w for w in websites if w.__name__ in wanted]


async def maincore():
    parser= ArgumentParser(description=f"holehe v{__version__}")
    parser.add_argument("email",
                    nargs='*', metavar='EMAIL',
                    help="Target Email")
    parser.add_argument("--only-used", default=False, required=False,action="store_true",dest="onlyused",
                    help="Displays only the sites used by the target email address.")
    parser.add_argument("--no-color", default=False, required=False,action="store_true",dest="nocolor",
                    help="Don't color terminal output")
    parser.add_argument("--no-clear", default=False, required=False,action="store_true",dest="noclear",
                    help="Do not clear the terminal to display the results")
    parser.add_argument("-NP","--no-password-recovery", default=False, required=False,action="store_true",dest="nopasswordrecovery",
                    help="Do not try password recovery on the websites")
    parser.add_argument("-C","--csv", default=False, required=False,action="store_true",dest="csvoutput",
                    help="Create a CSV with the results")
    parser.add_argument("-T","--timeout", type=int , default=10, required=False,dest="timeout",
                    help="Set max timeout value (default 10)")
    parser.add_argument("--concurrency", type=int, default=10, required=False, dest="concurrency",
                    help="Max concurrent site checks (default 10)")
    parser.add_argument("--retries", type=int, default=2, required=False, dest="retries",
                    help="Extra passes for rate-limited sites only (default 2)")
    parser.add_argument("--retry-delay", type=float, default=3.0, required=False, dest="retrydelay",
                    help="Seconds to wait before each rate-limit retry (default 3)")

    parser.add_argument("--only", nargs="+", default=None, dest="only_modules",
                    help="Only check these modules/domains (space or comma separated)")
    parser.add_argument("--exclude", nargs="+", default=None, dest="exclude_modules",
                    help="Skip these modules/domains (space or comma separated)")
    parser.add_argument("--include-inactive", default=False, action="store_true", dest="include_inactive",
                    help="Also run inactive modules (webshops without public profiles)")
    parser.add_argument("--list-sites", default=False, action="store_true", dest="list_sites",
                    help="List available modules and exit")
    parser.add_argument("--proxy", default=None, dest="proxy",
                    help="Proxy URL (http://, socks5://); host:port means http")
    parser.add_argument("--proxy-file", default=None, dest="proxy_file",
                    help="File with one proxy per line; rotated on 429 / connection errors")
    parser.add_argument("--delay", type=float, default=0.0, dest="delay",
                    help="Max random pause (s) between requests, enables 429 backoff (default 0 = off)")

    check_update()
    args = parser.parse_args()
    if args.list_sites:
        list_available_sites(import_submodules("holehe.modules"))
    if not args.email:
        parser.error("the following arguments are required: EMAIL")
    if args.proxy_file and not os.path.isfile(args.proxy_file):
        exit(f"[-] Proxy file not found: {args.proxy_file}")
    credit()
    email=args.email[0]

    if not is_email(email):
        exit("[-] Please enter a target email ! \nExample : holehe email@example.com")

    # Import Modules
    modules = import_submodules("holehe.modules")
    websites = get_functions(modules,args)
    if not websites:
        exit("[-] No modules left after --only/--exclude")
    # Get timeout
    timeout=args.timeout
    # Start time
    start_time = time.time()
    # Bound concurrency: unbounded nursery.start_soon floods sites and
    # inflates false rate-limits / timeouts under shared httpx client.
    limits = httpx.Limits(max_connections=args.concurrency,
                          max_keepalive_connections=args.concurrency)
    client = httpx.AsyncClient(timeout=timeout, limits=limits, follow_redirects=True)
    if args.proxy or args.proxy_file or args.delay > 0:
        await client.aclose()
        client = ClientManager(proxy=args.proxy, proxy_file=args.proxy_file, timeout=timeout,
                               min_delay=args.delay / 3, max_delay=args.delay)

    out = await run_websites(websites, email, client, args.concurrency)

    # Re-check only sites that reported rateLimit (often transient).
    retries = max(0, args.retries)
    for attempt in range(1, retries + 1):
        limited_names = [r["name"] for r in out if r.get("rateLimit")]
        if not limited_names:
            break
        retry_modules = modules_for_names(websites, limited_names)
        print(f"[*] Retry {attempt}/{retries}: {len(retry_modules)} rate-limited site(s) "
              f"(waiting {args.retrydelay}s)...")
        await trio.sleep(args.retrydelay)
        # Slightly lower concurrency on retries to ease pressure
        retry_conc = max(1, min(args.concurrency, max(3, args.concurrency // 2)))
        refreshed = await run_websites(retry_modules, email, client, retry_conc)
        out = merge_results(out, refreshed)

    out = sorted(out, key=lambda i: i['name'])
    if not isinstance(client, ClientManager):
        await client.aclose()
    # Print the result
    print_result(out,args,email,start_time,websites)
    credit()
    # Export results
    export_csv(out,args,email)

def main():
    trio.run(maincore)
