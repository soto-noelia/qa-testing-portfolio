import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-002: Validar mensaje de error con credenciales inválidas
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-002
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'invalid_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'invalid_password')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Login/label_error'),
    'Epic sadface: Username and password do not match any user in this service')

WebUI.closeBrowser()
