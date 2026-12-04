from holehe.modules.shopping.magento_nl._magento import magento_check


async def hulpmiddelwereld(email, client, out):
    await magento_check("hulpmiddelwereld", "hulpmiddelwereld.nl", "https://www.hulpmiddelwereld.nl", "test@test.nl", email, client, out)
