from holehe.modules.shopping.magento_nl._magento import magento_check


async def butchery(email, client, out):
    await magento_check("butchery", "butchery.nl", "https://www.butchery.nl", "test@test.nl", email, client, out)
