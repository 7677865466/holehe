from holehe.modules.shopping.magento_nl._magento import magento_check


async def lutz(email, client, out):
    await magento_check("lutz", "lutz.nl", "https://www.lutz.nl", "test@hotmail.com", email, client, out)
