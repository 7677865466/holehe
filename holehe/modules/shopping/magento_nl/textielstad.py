from holehe.modules.shopping.magento_nl._magento import magento_check


async def textielstad(email, client, out):
    await magento_check("textielstad", "textielstad.nl", "https://www.textielstad.nl", "test@gmail.com", email, client, out)
