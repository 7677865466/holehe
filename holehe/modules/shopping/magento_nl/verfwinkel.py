from holehe.modules.shopping.magento_nl._magento import magento_check


async def verfwinkel(email, client, out):
    await magento_check("verfwinkel", "verfwinkel.nl", "https://www.verfwinkel.nl", "test@test.com", email, client, out)
