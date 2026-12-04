from holehe.modules.shopping.magento_nl._magento import magento_check


async def telstarsurf(email, client, out):
    await magento_check("telstarsurf", "telstarsurf.nl", "https://www.telstarsurf.nl", "test@test.nl", email, client, out)
