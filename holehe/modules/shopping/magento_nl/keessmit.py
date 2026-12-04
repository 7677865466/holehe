from holehe.modules.shopping.magento_nl._magento import magento_check


async def keessmit(email, client, out):
    await magento_check("keessmit", "keessmit.nl", "https://www.keessmit.nl", "test@gmail.com", email, client, out)
