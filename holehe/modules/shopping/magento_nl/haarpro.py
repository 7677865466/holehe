from holehe.modules.shopping.magento_nl._magento import magento_check


async def haarpro(email, client, out):
    await magento_check("haarpro", "haarpro.nl", "https://www.haarpro.nl", "test@test.nl", email, client, out)
