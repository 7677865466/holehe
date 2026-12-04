from holehe.modules.shopping.magento_nl._magento import magento_check


async def koffiehenk(email, client, out):
    await magento_check("koffiehenk", "koffiehenk.nl", "https://www.koffiehenk.nl", "test@gmail.com", email, client, out)
