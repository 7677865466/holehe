from holehe.modules.shopping.magento_nl._magento import magento_check


async def gigameubel(email, client, out):
    await magento_check("gigameubel", "gigameubel.nl", "https://www.gigameubel.nl", "test@test.nl", email, client, out)
