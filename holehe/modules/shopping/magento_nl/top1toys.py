from holehe.modules.shopping.magento_nl._magento import magento_check


async def top1toys(email, client, out):
    await magento_check("top1toys", "top1toys.nl", "https://www.top1toys.nl", "test@test.nl", email, client, out)
