from holehe.modules.shopping.magento_nl._magento import magento_check


async def coen_plus(email, client, out):
    await magento_check("coen_plus", "coen-plus.nl", "https://www.coen-plus.nl", "test@test.nl", email, client, out)
