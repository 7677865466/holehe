from holehe.modules.shopping.magento_nl._magento import magento_check


async def kunststofbouwmateriaal(email, client, out):
    await magento_check("kunststofbouwmateriaal", "kunststofbouwmateriaal.nl", "https://www.kunststofbouwmateriaal.nl", "info@kunststofbouwmateriaal.nl", email, client, out)
