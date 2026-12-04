from holehe.modules.shopping.magento_nl._magento import magento_check


async def fundesign(email, client, out):
    await magento_check("fundesign", "fundesign.nl", "https://www.fundesign.nl", "info@fundesign.nl", email, client, out)
