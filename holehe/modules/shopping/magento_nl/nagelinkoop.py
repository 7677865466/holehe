from holehe.modules.shopping.magento_nl._magento import magento_check


async def nagelinkoop(email, client, out):
    await magento_check("nagelinkoop", "nagelinkoop.nl", "https://www.nagelinkoop.nl", "info@nagelinkoop.nl", email, client, out)
