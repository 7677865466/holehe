from holehe.modules.shopping.magento_nl._magento import magento_check


async def haarshop(email, client, out):
    await magento_check("haarshop", "haarshop.nl", "https://www.haarshop.nl", "test@test.nl", email, client, out)
