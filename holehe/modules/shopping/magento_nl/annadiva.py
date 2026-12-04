from holehe.modules.shopping.magento_nl._magento import magento_check


async def annadiva(email, client, out):
    await magento_check("annadiva", "annadiva.nl", "https://www.annadiva.nl", "test@gmail.com", email, client, out)
