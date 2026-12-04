from holehe.modules.shopping.magento_nl._magento import magento_check


async def workmanstore(email, client, out):
    await magento_check("workmanstore", "workmanstore.nl", "https://www.workmanstore.nl", "test@gmail.com", email, client, out)
