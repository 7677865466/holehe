from holehe.modules.shopping.magento_nl._magento import magento_check


async def hobo(email, client, out):
    await magento_check("hobo", "hobo.nl", "https://www.hobo.nl", "test@test.com", email, client, out)
