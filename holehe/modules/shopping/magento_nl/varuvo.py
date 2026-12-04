from holehe.modules.shopping.magento_nl._magento import magento_check


async def varuvo(email, client, out):
    await magento_check("varuvo", "varuvo.nl", "https://www.varuvo.nl", "test@gmail.com", email, client, out)
