from holehe.modules.shopping.magento_nl._magento import magento_check


async def dirckiii(email, client, out):
    await magento_check("dirckiii", "dirckiii.nl", "https://www.dirckiii.nl", "info@dirckiii.nl", email, client, out)
