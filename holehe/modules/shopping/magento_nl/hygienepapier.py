from holehe.modules.shopping.magento_nl._magento import magento_check


async def hygienepapier(email, client, out):
    await magento_check("hygienepapier", "hygienepapier.nl", "https://www.hygienepapier.nl", "test@test.nl", email, client, out)
