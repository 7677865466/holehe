from holehe.modules.shopping.magento_nl._magento import magento_check


async def tuinmaximaal(email, client, out):
    await magento_check("tuinmaximaal", "tuinmaximaal.nl", "https://www.tuinmaximaal.nl", "test@gmail.com", email, client, out)
