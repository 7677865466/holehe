from holehe.modules.shopping.magento_nl._magento import magento_check


async def gyzs(email, client, out):
    await magento_check("gyzs", "gyzs.nl", "https://www.gyzs.nl", "test@gmail.com", email, client, out)
