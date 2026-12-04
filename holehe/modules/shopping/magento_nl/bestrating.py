from holehe.modules.shopping.magento_nl._magento import magento_check


async def bestrating(email, client, out):
    await magento_check("bestrating", "bestrating.nl", "https://www.bestrating.nl", "info@bestrating.nl", email, client, out)
