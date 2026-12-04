from holehe.modules.shopping.magento_nl._magento import magento_check


async def gloeilampgoedkoop(email, client, out):
    await magento_check("gloeilampgoedkoop", "gloeilampgoedkoop.nl", "https://www.gloeilampgoedkoop.nl", "test@gmail.com", email, client, out)
