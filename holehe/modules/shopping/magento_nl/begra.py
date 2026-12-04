from holehe.modules.shopping.magento_nl._magento import magento_check


async def begra(email, client, out):
    await magento_check("begra", "begra.nl", "https://www.begra.nl", "test@test.nl", email, client, out)
