from holehe.modules.shopping.magento_nl._magento import magento_check


async def weidswonenenslapen(email, client, out):
    await magento_check("weidswonenenslapen", "weidswonenenslapen.nl", "https://www.weidswonenenslapen.nl", "info@weidswonenenslapen.nl", email, client, out)
