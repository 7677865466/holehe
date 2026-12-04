from holehe.modules.shopping.magento_nl._magento import magento_check


async def xenos(email, client, out):
    await magento_check("xenos", "xenos.nl", "https://www.xenos.nl", "test@gmail.com", email, client, out)
