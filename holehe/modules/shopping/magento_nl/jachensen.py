from holehe.modules.shopping.magento_nl._magento import magento_check


async def jachensen(email, client, out):
    await magento_check("jachensen", "jachensen.nl", "https://www.jachensen.nl", "test@gmail.com", email, client, out)
