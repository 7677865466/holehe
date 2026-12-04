from holehe.modules.shopping.magento_nl._magento import magento_check


async def vogelbeschermingshop(email, client, out):
    await magento_check("vogelbeschermingshop", "vogelbeschermingshop.nl", "https://www.vogelbeschermingshop.nl", "info@vogelbeschermingshop.nl", email, client, out)
