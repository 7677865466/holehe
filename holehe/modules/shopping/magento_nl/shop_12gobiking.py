from holehe.modules.shopping.magento_nl._magento import magento_check


async def shop_12gobiking(email, client, out):
    await magento_check("shop_12gobiking", "12gobiking.nl", "https://www.12gobiking.nl", "test@test.nl", email, client, out)
