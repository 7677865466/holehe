from holehe.modules.shopping.magento_nl._magento import magento_check


async def parfumerie(email, client, out):
    await magento_check("parfumerie", "parfumerie.nl", "https://www.parfumerie.nl", "test@test.nl", email, client, out)
