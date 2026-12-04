from holehe.modules.shopping.magento_nl._magento import magento_check


async def kitxpert(email, client, out):
    await magento_check("kitxpert", "kitxpert.nl", "https://www.kitxpert.nl", "test@test.nl", email, client, out)
