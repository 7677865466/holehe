from holehe.modules.shopping.magento_nl._magento import magento_check


async def baktotaal(email, client, out):
    await magento_check("baktotaal", "baktotaal.nl", "https://www.baktotaal.nl", "test@test.nl", email, client, out)
