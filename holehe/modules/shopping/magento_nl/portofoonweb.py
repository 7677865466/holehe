from holehe.modules.shopping.magento_nl._magento import magento_check


async def portofoonweb(email, client, out):
    await magento_check("portofoonweb", "portofoonweb.nl", "https://www.portofoonweb.nl", "test@gmail.com", email, client, out)
