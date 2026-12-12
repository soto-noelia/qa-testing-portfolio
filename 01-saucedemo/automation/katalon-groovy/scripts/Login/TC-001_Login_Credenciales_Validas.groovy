import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-001: Validar login con credenciales válidas
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-001
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'standard_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.verifyElementPresent(findTestObject('Page_SauceDemo/Inventory/list_inventory_item'), 5)
WebUI.verifyElementNotPresent(findTestObject('Page_SauceDemo/Login/label_error'), 5, FailureHandling.OPTIONAL)

WebUI.closeBrowser()
