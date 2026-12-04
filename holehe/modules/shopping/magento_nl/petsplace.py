from holehe.modules.shopping.magento_nl._magento import magento_check


async def petsplace(email, client, out):
    await magento_check("petsplace", "petsplace.nl", "https://www.petsplace.nl", "test@gmail.com", email, client, out)
