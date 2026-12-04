from holehe.modules.shopping.magento_nl._magento import magento_check


async def henkterhorst(email, client, out):
    await magento_check("henkterhorst", "henkterhorst.nl", "https://www.henkterhorst.nl", "test@test.nl", email, client, out)
