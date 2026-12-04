from holehe.modules.shopping.magento_nl._magento import magento_check


async def disposablediscounter(email, client, out):
    await magento_check("disposablediscounter", "disposablediscounter.nl", "https://www.disposablediscounter.nl", "test@gmail.com", email, client, out)
