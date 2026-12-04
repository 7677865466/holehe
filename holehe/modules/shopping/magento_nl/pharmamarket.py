from holehe.modules.shopping.magento_nl._magento import magento_check


async def pharmamarket(email, client, out):
    await magento_check("pharmamarket", "pharmamarket.nl", "https://www.pharmamarket.nl", "test@gmail.com", email, client, out)
