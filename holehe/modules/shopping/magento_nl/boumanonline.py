from holehe.modules.shopping.magento_nl._magento import magento_check


async def boumanonline(email, client, out):
    await magento_check("boumanonline", "boumanonline.nl", "https://www.boumanonline.nl", "test@gmail.com", email, client, out)
