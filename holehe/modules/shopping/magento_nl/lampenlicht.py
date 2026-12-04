from holehe.modules.shopping.magento_nl._magento import magento_check


async def lampenlicht(email, client, out):
    await magento_check("lampenlicht", "lampenlicht.nl", "https://www.lampenlicht.nl", "test@gmail.com", email, client, out)
