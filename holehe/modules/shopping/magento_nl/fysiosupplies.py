from holehe.modules.shopping.magento_nl._magento import magento_check


async def fysiosupplies(email, client, out):
    await magento_check("fysiosupplies", "fysiosupplies.nl", "https://www.fysiosupplies.nl", "test@test.nl", email, client, out)
