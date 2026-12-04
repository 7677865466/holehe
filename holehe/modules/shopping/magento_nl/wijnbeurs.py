from holehe.modules.shopping.magento_nl._magento import magento_check


async def wijnbeurs(email, client, out):
    await magento_check("wijnbeurs", "wijnbeurs.nl", "https://www.wijnbeurs.nl", "test@gmail.com", email, client, out)
