from holehe.modules.shopping.magento_nl._magento import magento_check


async def weddingdeco(email, client, out):
    await magento_check("weddingdeco", "weddingdeco.nl", "https://www.weddingdeco.nl", "info@weddingdeco.nl", email, client, out)
