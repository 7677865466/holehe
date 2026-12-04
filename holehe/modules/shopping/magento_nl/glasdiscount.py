from holehe.modules.shopping.magento_nl._magento import magento_check


async def glasdiscount(email, client, out):
    await magento_check("glasdiscount", "glasdiscount.nl", "https://www.glasdiscount.nl", "test@test.nl", email, client, out)
