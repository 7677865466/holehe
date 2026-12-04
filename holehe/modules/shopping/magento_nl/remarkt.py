from holehe.modules.shopping.magento_nl._magento import magento_check


async def remarkt(email, client, out):
    await magento_check("remarkt", "remarkt.nl", "https://www.remarkt.nl", "test@test.nl", email, client, out)
