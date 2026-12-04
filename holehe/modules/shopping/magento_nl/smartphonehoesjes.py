from holehe.modules.shopping.magento_nl._magento import magento_check


async def smartphonehoesjes(email, client, out):
    await magento_check("smartphonehoesjes", "smartphonehoesjes.nl", "https://www.smartphonehoesjes.nl", "test@gmail.com", email, client, out)
