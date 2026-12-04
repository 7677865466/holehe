from holehe.modules.shopping.magento_nl._magento import magento_check


async def haibu(email, client, out):
    await magento_check("haibu", "haibu.nl", "https://www.haibu.nl", "test@gmail.com", email, client, out)
