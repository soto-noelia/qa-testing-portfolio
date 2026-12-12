import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-020: Validar finalización de compra con múltiples productos
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-020
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.click(findTestObject('Page_SauceDemo/Cart/button_add_to_cart_backpack'))
WebUI.click(findTestObject('Page_SauceDemo/Cart/button_add_to_cart_bike_light'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Inventory/label_cart_badge'), '2')

WebUI.click(findTestObject('Page_SauceDemo/Inventory/link_cart'))
WebUI.click(findTestObject('Page_SauceDemo/Cart/button_checkout'))

WebUI.setText(findTestObject('Page_SauceDemo/Checkout/input_first_name'), 'Noelia')
WebUI.setText(findTestObject('Page_SauceDemo/Checkout/input_last_name'), 'QA')
WebUI.setText(findTestObject('Page_SauceDemo/Checkout/input_postal_code'), '5000')
WebUI.click(findTestObject('Page_SauceDemo/Checkout/button_continue'))

WebUI.verifyElementPresent(findTestObject('Page_SauceDemo/Checkout/label_summary_total'), 5)

WebUI.click(findTestObject('Page_SauceDemo/Checkout/button_finish'))
WebUI.verifyElementText(findTestObject('Page_SauceDemo/Checkout/label_complete_header'), 'Thank you for your order!')

WebUI.closeBrowser()
