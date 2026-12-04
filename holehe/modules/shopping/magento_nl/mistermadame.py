from holehe.modules.shopping.magento_nl._magento import magento_check


async def mistermadame(email, client, out):
    await magento_check("mistermadame", "mistermadame.nl", "https://www.mistermadame.nl", "test@test.nl", email, client, out)
