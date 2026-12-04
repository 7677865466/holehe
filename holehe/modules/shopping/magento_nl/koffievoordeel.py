from holehe.modules.shopping.magento_nl._magento import magento_check


async def koffievoordeel(email, client, out):
    await magento_check("koffievoordeel", "koffievoordeel.nl", "https://www.koffievoordeel.nl", "test@gmail.com", email, client, out)
