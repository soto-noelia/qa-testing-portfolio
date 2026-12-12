import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-006: Validar agregado de productos al carrito
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-006
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.click(findTestObject('Page_SauceDemo/Cart/button_add_to_cart_backpack'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Inventory/label_cart_badge'), '1')

WebUI.click(findTestObject('Page_SauceDemo/Inventory/link_cart'))
WebUI.verifyElementPresent(findTestObject('Page_SauceDemo/Cart/list_cart_item'), 5)

WebUI.closeBrowser()
