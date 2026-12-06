# **Holehe OSINT - Email to Registered Accounts**
👋 Hi there! For any professional inquiries or collaborations, please reach out to me at:
megadose@protonmail.com

📧 Preferably, use your professional email for correspondence. Let's keep it short and sweet, and all in English!

![](https://files.catbox.moe/5we2ya.png)
![PyPI](https://img.shields.io/pypi/v/holehe) ![PyPI - Week](https://img.shields.io/pypi/dw/holehe) ![PyPI - Downloads](https://static.pepy.tech/badge/holehe) ![PyPI - License](https://img.shields.io/pypi/l/holehe)

# [Holehe Online Version](https://osint.industries/)

## **Summary**

*Efficiently finding registered accounts from emails.*

Holehe checks if an email is attached to an account on sites like twitter, instagram, imgur and more than 120 others.

+ Retrieves information using the forgotten password function.
+ **[Does not alert the target email.](https://github.com/megadose/holehe/issues/12)**
+ Runs on [Python 3](https://www.python.org/downloads/release/python-370/).
## 🛠️ Installation

### With PyPI

```pip3 install holehe```

### With Github

```bash
git clone https://github.com/megadose/holehe.git
cd holehe/
pip3 install .
```

### With Docker (To keep things comparmentalized)
*<font style="color: #f00;">Note docker-buildx required</font>*
```bash
docker buildx build -t my-holehe-image .
docker run my-holehe-image test@gmail.com
```
You can then create an alias by adding the following to your .bashrc/.zshrc etc.
```ini
alias holehe='docker run my-holehe-image holehe'
```

## Quick Start

Holehe can be run from the CLI and rapidly embedded within existing python applications.
### 📚 CLI Example

```bash
holehe test@gmail.com
```

Useful options:

```bash
holehe test@gmail.com --only-used -C          # only show hits, export CSV
holehe --list-sites                            # list modules and domains
holehe test@gmail.com --only github twitter.com
holehe test@gmail.com --exclude pornhub,xvideos
holehe test@gmail.com --include-inactive        # also run inactive modules (see below)
holehe test@gmail.com --concurrency 50 --retries 2
holehe test@gmail.com --proxy socks5://127.0.0.1:9050
holehe test@gmail.com --proxy-file proxies.txt --delay 1.5   # rotate on 429/blocks, pace requests
```

Inactive modules: the Dutch webshops (`shopping/magento_nl/*`, ekoplaza, vevor,
vegaoo, deloox) work but have no public profile to follow up on, so they are
skipped by default. `--include-inactive` runs them all; naming one in `--only`
runs just that one. `--list-sites` marks them as inactive.
### 📈 Python Example

```python
import trio
import httpx

from holehe.modules.social_media.snapchat import snapchat


async def main():
    email = "test@gmail.com"
    out = []
    client = httpx.AsyncClient()

    await snapchat(email, client, out)

    print(out)
    await client.aclose()

trio.run(main)
```
![](https://github.com/megadose/gif-demo/raw/master/holehe-demo.gif)
## Module Output

For each module, data is returned in a standard dictionary with the following json-equivalent format :
```json
{
  "name": "example",
  "rateLimit": false,
  "exists": true,
  "emailrecovery": "ex****e@gmail.com",
  "phoneNumber": "0*******78",
  "others": null
}
```

- rateLimit : Lets you know if you've been rate-limited.
- exists : If an account exists for the email on that service.
- emailrecovery : Sometimes partially obfuscated recovery emails are returned.
- phoneNumber : Sometimes partially obfuscated recovery phone numbers are returned.
- others : Any extra info.


Rate limit? Change your IP.


## Maltego Transform : [Holehe Maltego](https://github.com/megadose/holehe-maltego)

## Thank you to :

- [navlys](https://twitter.com/navlys_/)
- [Chris](https://twitter.com/chris_kirsch)
- [socialscan](https://pypi.org/project/socialscan/)
- [UhOh365](https://github.com/Raikia/UhOh365)
- [soxoj](https://github.com/soxoj)
- [mxrch](https://github.com/mxrch) (and for the logo)
- [novitae](https://github.com/novitae)

## Donations

For BTC Donations : 1FHDM49QfZX6pJmhjLE5tB2K6CaTLMZpXZ

## 📝 License

[GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.fr.html)

Built for educational purposes only.

## Modules
| Name                | Domain                                 | Method            | Frequent Rate Limit |
|---------------------|----------------------------------------|-------------------| ------------------- |
| aboutme             | about.me                               | register          | ✘               |
| adobe               | adobe.com                              | password recovery | ✘               |
| amazon              | amazon.com                             | login             | ✘               |
| amocrm              | amocrm.com                             | register          | ✘               |
| annadiva            | annadiva.nl                            | other             | ✘               |
| anydo               | any.do                                 | login             | ✔               |
| archive             | archive.org                            | register          | ✘               |
| armurerieauxerre    | armurerie-auxerre.com                  | register          | ✘               |
| atlassian           | atlassian.com                          | register          | ✘               |
| axonaut             | axonaut.com                            | register          | ✘               |
| babeshows           | babeshows.co.uk                        | register          | ✘               |
| babylux             | babylux.nl                             | other             | ✘               |
| badeggsonline       | badeggsonline.com                      | register          | ✘               |
| baktotaal           | baktotaal.nl                           | other             | ✘               |
| begra               | begra.nl                               | other             | ✘               |
| belongesports       | belong.gg                              | register          | ✘               |
| besled              | besled.nl                              | other             | ✘               |
| bestrating          | bestrating.nl                          | other             | ✘               |
| biosmods            | bios-mods.com                          | register          | ✘               |
| biotechnologyforums | biotechnologyforums.com                | register          | ✘               |
| bitmoji             | bitmoji.com                            | login             | ✘               |
| blablacar           | blablacar.com                          | register          | ✔               |
| blackworldforum     | blackworldforum.com                    | register          | ✔               |
| blip                | blip.fm                                | register          | ✔               |
| blitzortung         | forum.blitzortung.org                  | register          | ✘               |
| bluegrassrivals     | bluegrassrivals.com                    | register          | ✘               |
| bodybuilding        | bodybuilding.com                       | register          | ✘               |
| boumanonline        | boumanonline.nl                        | other             | ✘               |
| btndehaas           | btndehaas.nl                           | other             | ✘               |
| butchery            | butchery.nl                            | other             | ✘               |
| buymeacoffee        | buymeacoffee.com                       | register          | ✔               |
| cambridgemt         | discussion.cambridge-mt.com            | register          | ✘               |
| caringbridge        | caringbridge.org                       | register          | ✘               |
| chinaphonearena     | chinaphonearena.com                    | register          | ✘               |
| chromeburner        | chromeburner.nl                        | other             | ✘               |
| clashfarmer         | clashfarmer.com                        | register          | ✔               |
| codecademy          | codecademy.com                         | register          | ✔               |
| codeigniter         | forum.codeigniter.com                  | register          | ✘               |
| codepen             | codepen.io                             | register          | ✘               |
| coen_plus           | coen-plus.nl                           | other             | ✘               |
| colaris             | colaris.nl                             | other             | ✘               |
| coroflot            | coroflot.com                           | register          | ✘               |
| cpaelites           | cpaelites.com                          | register          | ✘               |
| cpahero             | cpahero.com                            | register          | ✘               |
| cracked_to          | cracked.to                             | register          | ✔               |
| crevado             | crevado.com                            | register          | ✔               |
| cu2                 | cu2.nl                                 | register          | ✘               |
| defeestspecialist   | defeestspecialist.nl                   | other             | ✘               |
| deloox              | deloox.nl                              | register          | ✘               |
| demonforums         | demonforums.net                        | register          | ✔               |
| designstoel4u       | designstoel4u.nl                       | other             | ✘               |
| devrant             | devrant.com                            | register          | ✘               |
| dieetwebshop        | dieetwebshop.nl                        | other             | ✘               |
| diigo               | diigo.com                              | register          | ✘               |
| dirckiii            | dirckiii.nl                            | other             | ✘               |
| discord             | discord.com                            | register          | ✘               |
| disposablediscounter | disposablediscounter.nl                | other             | ✘               |
| docker              | docker.com                             | register          | ✘               |
| dominosfr           | dominos.fr                             | register          | ✔               |
| ebay                | ebay.com                               | login             | ✔               |
| ekoplaza            | ekoplaza.nl                            | register          | ✘               |
| ello                | ello.co                                | register          | ✘               |
| envato              | envato.com                             | register          | ✘               |
| eventbrite          | eventbrite.com                         | login             | ✘               |
| fanpop              | fanpop.com                             | register          | ✘               |
| firefox             | firefox.com                            | register          | ✘               |
| flickr              | flickr.com                             | login             | ✘               |
| flingder            | flingder.nl                            | register          | ✘               |
| fotka               | fotka.com                              | login             | ✔               |
| freelancer          | freelancer.com                         | register          | ✘               |
| freiberg            | drachenhort.user.stunet.tu-freiberg.de | register          | ✘               |
| fundesign           | fundesign.nl                           | other             | ✘               |
| fysiosupplies       | fysiosupplies.nl                       | other             | ✘               |
| gameliner           | gameliner.nl                           | register          | ✘               |
| garmin              | garmin.com                             | register          | ✔               |
| gigameubel          | gigameubel.nl                          | other             | ✘               |
| github              | github.com                             | register          | ✘               |
| glasdiscount        | glasdiscount.nl                        | other             | ✘               |
| gloeilampgoedkoop   | gloeilampgoedkoop.nl                   | other             | ✘               |
| google              | google.com                             | register          | ✔               |
| gravatar            | gravatar.com                           | other             | ✘               |
| gyzs                | gyzs.nl                                | other             | ✘               |
| haarpro             | haarpro.nl                             | other             | ✘               |
| haarshop            | haarshop.nl                            | other             | ✘               |
| haibu               | haibu.nl                               | other             | ✘               |
| henkterhorst        | henkterhorst.nl                        | other             | ✘               |
| hobo                | hobo.nl                                | other             | ✘               |
| houtenbouwmaterialen | houtenbouwmaterialen.nl                | other             | ✘               |
| hubspot             | hubspot.com                            | login             | ✘               |
| huizenvinder        | huizenvinder.nl                        | register          | ✘               |
| hulpmiddelwereld    | hulpmiddelwereld.nl                    | other             | ✘               |
| hygienepapier       | hygienepapier.nl                       | other             | ✘               |
| imgur               | imgur.com                              | register          | ✔               |
| insightly           | insightly.com                          | login             | ✘               |
| instagram           | instagram.com                          | register          | ✔               |
| intratuin           | intratuin.nl                           | other             | ✘               |
| issuu               | issuu.com                              | register          | ✘               |
| jachensen           | jachensen.nl                           | other             | ✘               |
| kamer               | kamer.nl                               | register          | ✘               |
| keessmit            | keessmit.nl                            | other             | ✘               |
| kitxpert            | kitxpert.nl                            | other             | ✘               |
| koditv              | forum.kodi.tv                          | register          | ✘               |
| koffiehenk          | koffiehenk.nl                          | other             | ✘               |
| koffievoordeel      | koffievoordeel.nl                      | other             | ✘               |
| komoot              | komoot.com                             | register          | ✔               |
| kunststofbouwmateriaal | kunststofbouwmateriaal.nl              | other             | ✘               |
| lampenlicht         | lampenlicht.nl                         | other             | ✘               |
| laposte             | laposte.fr                             | register          | ✘               |
| lastfm              | last.fm                                | register          | ✘               |
| lastpass            | lastpass.com                           | register          | ✘               |
| lemonde             | lemonde.fr                             | register          | ✔               | 
| lutz                | lutz.nl                                | other             | ✘               |
| mail_ru             | mail.ru                                | password recovery | ✘               |
| mamaloes            | mamaloes.nl                            | other             | ✘               |
| miro                | miro.com                               | register          | ✘               |
| mistermadame        | mistermadame.nl                        | other             | ✘               |
| mybb                | community.mybb.com                     | register          | ✘               |
| myspace             | myspace.com                            | register          | ✘               |
| nagelinkoop         | nagelinkoop.nl                         | other             | ✘               |
| nattyornot          | nattyornotforum.nattyornot.com         | register          | ✘               |
| naturabuy           | naturabuy.fr                           | register          | ✘               |
| ndemiccreations     | forum.ndemiccreations.com              | register          | ✘               |
| nextpvr             | forums.nextpvr.com                     | register          | ✘               |
| nike                | nike.com                               | register          | ✘               |
| nimble              | nimble.com                             | register          | ✘               |
| nocrm               | nocrm.io                               | register          | ✘               |
| nutshell            | nutshell.com                           | register          | ✘               |
| odnoklassniki       | ok.ru                                  | password recovery | ✘               |
| office365           | office365.com                          | other             | ✔               |
| oliehandel          | oliehandel.nl                          | other             | ✘               |
| onlinesequencer     | onlinesequencer.net                    | register          | ✘               |
| openhaardhout_gigant | openhaardhout-gigant.nl                | other             | ✘               |
| orientalwebshop     | orientalwebshop.nl                     | other             | ✘               |
| osu                 | osu.ppy.sh                             | register          | ✘               |
| parfumerie          | parfumerie.nl                          | other             | ✘               |
| parler              | parler.com                             | login             | ✘               |
| partydeco           | partydeco.nl                           | other             | ✘               |
| patreon             | patreon.com                            | login             | ✔               |
| petiteamelie        | petiteamelie.nl                        | other             | ✘               |
| petsplace           | petsplace.nl                           | other             | ✘               |
| pharmamarket        | pharmamarket.nl                        | other             | ✘               |
| pinterest           | pinterest.com                          | register          | ✘               |
| pipedrive           | pipedrive.com                          | register          | ✘               |
| plurk               | plurk.com                              | register          | ✘               |
| pornhub             | pornhub.com                            | register          | ✘               |
| portofoonweb        | portofoonweb.nl                        | other             | ✘               |
| prenatal            | prenatal.nl                            | other             | ✘               |
| protonmail          | protonmail.ch                          | other             | ✘               |
| quora               | quora.com                              | register          | ✘               |
| raintechshop        | raintechshop.nl                        | other             | ✘               |
| rambler             | rambler.ru                             | register          | ✘               |
| redtube             | redtube.com                            | register          | ✘               |
| remarkt             | remarkt.nl                             | other             | ✘               |
| replit              | replit.com                             | register          | ✔               |
| seoclerks           | seoclerks.com                          | register          | ✘               |
| serieusflirten      | serieusflirten.nl                      | register          | ✘               |
| sevencups           | 7cups.com                              | register          | ✔               |
| shop_12gobiking     | 12gobiking.nl                          | other             | ✘               |
| skiwebshop          | skiwebshop.nl                          | other             | ✘               |
| sleiderink          | sleiderink.nl                          | other             | ✘               |
| smartphonehoesjes   | smartphonehoesjes.nl                   | other             | ✘               |
| smule               | smule.com                              | register          | ✔               |
| snapchat            | snapchat.com                           | login             | ✘               |
| snarenshop          | snarenshop.nl                          | other             | ✘               |
| soundcloud          | soundcloud.com                         | register          | ✘               |
| sporcle             | sporcle.com                            | register          | ✘               |
| spotify             | spotify.com                            | register          | ✔               |
| strava              | strava.com                             | register          | ✘               |
| taringa             | taringa.net                            | register          | ✔               |
| teamleader          | teamleader.com                         | register          | ✘               |
| teamtreehouse       | teamtreehouse.com                      | register          | ✘               |
| tekno               | tekno.nl                               | other             | ✘               |
| tellonym            | tellonym.me                            | register          | ✘               |
| telstarsurf         | telstarsurf.nl                         | other             | ✘               |
| terstal             | terstal.nl                             | other             | ✘               |
| textielstad         | textielstad.nl                         | other             | ✘               |
| thecardboard        | thecardboard.org                       | register          | ✘               |
| therianguide        | forums.therian-guide.com               | register          | ✘               |
| thevapingforum      | thevapingforum.com                     | register          | ✘               |
| toolnation          | toolnation.nl                          | other             | ✘               |
| top1toys            | top1toys.nl                            | other             | ✘               |
| toppy               | toppy.nl                               | other             | ✘               |
| tribalwars          | tribalwars.nl                          | register          | ✘               |
| tuinmaximaal        | tuinmaximaal.nl                        | other             | ✘               |
| tumblr              | tumblr.com                             | register          | ✘               |
| tunefind            | tunefind.com                           | register          | ✔               |
| twitter             | twitter.com                            | register          | ✘               |
| varuvo              | varuvo.nl                              | other             | ✘               |
| vegaoo              | vegaoo.nl                              | register          | ✘               |
| verfwinkel          | verfwinkel.nl                          | other             | ✘               |
| vevor               | vevor.nl                               | register          | ✘               |
| vivara              | vivara.nl                              | other             | ✘               |
| vivino              | vivino.com                             | register          | ✘               |
| vogelbeschermingshop | vogelbeschermingshop.nl                | other             | ✘               |
| voorkappers         | voorkappers.nl                         | other             | ✘               |
| voormijndier        | voormijndier.nl                        | other             | ✘               |
| voxmedia            | voxmedia.com                           | register          | ✘               |
| vrbo                | vrbo.com                               | register          | ✘               |
| vsco                | vsco.co                                | register          | ✘               |
| wattpad             | wattpad.com                            | register          | ✔               |
| weddingdeco         | weddingdeco.nl                         | other             | ✘               |
| weidswonenenslapen  | weidswonenenslapen.nl                  | other             | ✘               |
| wijnbeurs           | wijnbeurs.nl                           | other             | ✘               |
| wijnvoordeel        | wijnvoordeel.nl                        | other             | ✘               |
| wordpress           | wordpress                              | login             | ✘               |
| workmanstore        | workmanstore.nl                        | other             | ✘               |
| wykop               | wykop.pl                               | register          | ✔               |
| xenos               | xenos.nl                               | other             | ✘               |
| xnxx                | xnxx.com                               | register          | ✔               |
| xvideos             | xvideos.com                            | register          | ✘               |
| yahoo               | yahoo.com                              | login             | ✔               |
| youngcapital        | youngcapital.nl                        | register          | ✘               |
| zoho                | zoho.com                               | login             | ✔               |
| zoover              | zoover.nl                              | register          | ✘               |
