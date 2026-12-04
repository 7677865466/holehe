from holehe.modules.shopping.magento_nl._magento import magento_check


async def terstal(email, client, out):
    await magento_check("terstal", "terstal.nl", "https://www.terstal.nl", "test@test.nl", email, client, out)
