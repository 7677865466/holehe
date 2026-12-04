from holehe.modules.shopping.magento_nl._magento import magento_check


async def mamaloes(email, client, out):
    await magento_check("mamaloes", "mamaloes.nl", "https://www.mamaloes.nl", "test@gmail.com", email, client, out)
