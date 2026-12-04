from holehe.modules.shopping.magento_nl._magento import magento_check


async def raintechshop(email, client, out):
    await magento_check("raintechshop", "raintechshop.nl", "https://www.raintechshop.nl", "info@raintechshop.nl", email, client, out)
