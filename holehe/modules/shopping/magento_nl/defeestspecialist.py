from holehe.modules.shopping.magento_nl._magento import magento_check


async def defeestspecialist(email, client, out):
    await magento_check("defeestspecialist", "defeestspecialist.nl", "https://www.defeestspecialist.nl", "info@defeestspecialist.nl", email, client, out)
