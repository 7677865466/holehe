from holehe.modules.shopping.magento_nl._magento import magento_check


async def petiteamelie(email, client, out):
    await magento_check("petiteamelie", "petiteamelie.nl", "https://www.petiteamelie.nl", "test@test.nl", email, client, out)
