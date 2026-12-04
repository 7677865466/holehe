from holehe.modules.shopping.magento_nl._magento import magento_check


async def intratuin(email, client, out):
    await magento_check("intratuin", "intratuin.nl", "https://www.intratuin.nl", "test@gmail.com", email, client, out)
