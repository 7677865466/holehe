from holehe.modules.shopping.magento_nl._magento import magento_check


async def tekno(email, client, out):
    await magento_check("tekno", "tekno.nl", "https://www.tekno.nl", "test@gmail.com", email, client, out)
