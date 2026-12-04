from holehe.modules.shopping.magento_nl._magento import magento_check


async def wijnvoordeel(email, client, out):
    await magento_check("wijnvoordeel", "wijnvoordeel.nl", "https://www.wijnvoordeel.nl", "test@gmail.com", email, client, out)
