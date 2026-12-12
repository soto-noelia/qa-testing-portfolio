import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-007: Validar eliminación de productos del carrito
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-007
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.click(findTestObject('Page_SauceDemo/Cart/button_add_to_cart_backpack'))
WebUI.click(findTestObject('Page_SauceDemo/Inventory/link_cart'))

WebUI.click(findTestObject('Page_SauceDemo/Cart/button_remove'))
WebUI.verifyElementNotPresent(findTestObject('Page_SauceDemo/Cart/list_cart_item'), 5)

WebUI.closeBrowser()
