from holehe.modules.shopping.magento_nl._magento import magento_check


async def babylux(email, client, out):
    await magento_check("babylux", "babylux.nl", "https://www.babylux.nl", "test@gmail.com", email, client, out)
