import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-008: Validar campos obligatorios del checkout
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-008
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.click(findTestObject('Page_SauceDemo/Cart/button_add_to_cart_backpack'))
WebUI.click(findTestObject('Page_SauceDemo/Inventory/link_cart'))
WebUI.click(findTestObject('Page_SauceDemo/Cart/button_checkout'))

// Dejamos los campos vacíos a propósito
WebUI.click(findTestObject('Page_SauceDemo/Checkout/button_continue'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Login/label_error'), 'Error: First Name is required')

WebUI.closeBrowser()
