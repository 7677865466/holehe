from holehe.modules.shopping.magento_nl._magento import magento_check


async def snarenshop(email, client, out):
    await magento_check("snarenshop", "snarenshop.nl", "https://www.snarenshop.nl", "test@gmail.com", email, client, out)
