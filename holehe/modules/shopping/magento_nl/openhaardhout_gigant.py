from holehe.modules.shopping.magento_nl._magento import magento_check


async def openhaardhout_gigant(email, client, out):
    await magento_check("openhaardhout_gigant", "openhaardhout-gigant.nl", "https://www.openhaardhout-gigant.nl", "test@gmail.com", email, client, out)
