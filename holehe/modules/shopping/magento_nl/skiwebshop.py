from holehe.modules.shopping.magento_nl._magento import magento_check


async def skiwebshop(email, client, out):
    await magento_check("skiwebshop", "skiwebshop.nl", "https://www.skiwebshop.nl", "test@test.nl", email, client, out)
