from holehe.modules.shopping.magento_nl._magento import magento_check


async def oliehandel(email, client, out):
    await magento_check("oliehandel", "oliehandel.nl", "https://www.oliehandel.nl", "test@gmail.com", email, client, out)
