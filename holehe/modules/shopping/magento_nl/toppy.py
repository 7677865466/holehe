from holehe.modules.shopping.magento_nl._magento import magento_check


async def toppy(email, client, out):
    await magento_check("toppy", "toppy.nl", "https://www.toppy.nl", "test@test.nl", email, client, out)
