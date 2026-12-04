from holehe.modules.shopping.magento_nl._magento import magento_check


async def colaris(email, client, out):
    await magento_check("colaris", "colaris.nl", "https://www.colaris.nl", "test@gmail.com", email, client, out)
