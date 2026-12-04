from holehe.modules.shopping.magento_nl._magento import magento_check


async def btndehaas(email, client, out):
    await magento_check("btndehaas", "btndehaas.nl", "https://www.btndehaas.nl", "test@gmail.com", email, client, out)
