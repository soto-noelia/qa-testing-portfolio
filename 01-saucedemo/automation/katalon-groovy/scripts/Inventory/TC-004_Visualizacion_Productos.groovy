import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-004: Validar visualización correcta de productos
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-004
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.verifyElementPresent(findTestObject('Page_SauceDemo/Inventory/list_inventory_item'), 5)

int totalProductos = WebUI.getNumberOfElements(findTestObject('Page_SauceDemo/Inventory/list_inventory_item'))
WebUI.verifyEqual(totalProductos, 6)

WebUI.closeBrowser()
