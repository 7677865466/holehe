from holehe.modules.shopping.magento_nl._magento import magento_check


async def dieetwebshop(email, client, out):
    await magento_check("dieetwebshop", "dieetwebshop.nl", "https://www.dieetwebshop.nl", "info@dieetwebshop.nl", email, client, out)
