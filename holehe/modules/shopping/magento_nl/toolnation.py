from holehe.modules.shopping.magento_nl._magento import magento_check


async def toolnation(email, client, out):
    await magento_check("toolnation", "toolnation.nl", "https://www.toolnation.nl", "test@gmail.com", email, client, out)
