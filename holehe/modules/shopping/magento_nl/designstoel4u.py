from holehe.modules.shopping.magento_nl._magento import magento_check


async def designstoel4u(email, client, out):
    await magento_check("designstoel4u", "designstoel4u.nl", "https://www.designstoel4u.nl", "test@test.com", email, client, out)
