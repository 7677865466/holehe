from holehe.modules.shopping.magento_nl._magento import magento_check


async def chromeburner(email, client, out):
    await magento_check("chromeburner", "chromeburner.nl", "https://www.chromeburner.nl", "test@test.com", email, client, out)
