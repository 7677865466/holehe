from holehe.modules.shopping.magento_nl._magento import magento_check


async def vivara(email, client, out):
    await magento_check("vivara", "vivara.nl", "https://www.vivara.nl", "test@test.nl", email, client, out)
