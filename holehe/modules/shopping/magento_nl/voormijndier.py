from holehe.modules.shopping.magento_nl._magento import magento_check


async def voormijndier(email, client, out):
    await magento_check("voormijndier", "voormijndier.nl", "https://www.voormijndier.nl", "test@test.nl", email, client, out)
