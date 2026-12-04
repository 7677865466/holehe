from holehe.modules.shopping.magento_nl._magento import magento_check


async def partydeco(email, client, out):
    await magento_check("partydeco", "partydeco.nl", "https://www.partydeco.nl", "info@partydeco.nl", email, client, out)
