from holehe.modules.shopping.magento_nl._magento import magento_check


async def houtenbouwmaterialen(email, client, out):
    await magento_check("houtenbouwmaterialen", "houtenbouwmaterialen.nl", "https://www.houtenbouwmaterialen.nl", "test@test.nl", email, client, out)
