from holehe.modules.shopping.magento_nl._magento import magento_check


async def sleiderink(email, client, out):
    await magento_check("sleiderink", "sleiderink.nl", "https://www.sleiderink.nl", "test@hotmail.com", email, client, out)
