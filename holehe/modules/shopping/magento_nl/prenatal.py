from holehe.modules.shopping.magento_nl._magento import magento_check


async def prenatal(email, client, out):
    await magento_check("prenatal", "prenatal.nl", "https://www.prenatal.nl", "test@gmail.com", email, client, out)
