from holehe.modules.shopping.magento_nl._magento import magento_check


async def orientalwebshop(email, client, out):
    await magento_check("orientalwebshop", "orientalwebshop.nl", "https://www.orientalwebshop.nl", "test@test.nl", email, client, out)
