from holehe.modules.shopping.magento_nl._magento import magento_check


async def besled(email, client, out):
    await magento_check("besled", "besled.nl", "https://www.besled.nl", "test@gmail.com", email, client, out)
