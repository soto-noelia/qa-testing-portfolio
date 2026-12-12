import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-003: Validar comportamiento con campos vacíos
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-003
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Login/label_error'),
    'Epic sadface: Username is required')

WebUI.closeBrowser()
