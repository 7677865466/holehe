from holehe.modules.shopping.magento_nl._magento import magento_check


async def voorkappers(email, client, out):
    await magento_check("voorkappers", "voorkappers.nl", "https://www.voorkappers.nl", "test@gmail.com", email, client, out)
