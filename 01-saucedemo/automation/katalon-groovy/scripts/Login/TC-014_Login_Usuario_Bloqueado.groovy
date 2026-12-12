import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUIBuiltInKeywords as WebUI

/*
 * TC-014: Validar login con usuario bloqueado (locked_out_user)
 * Referencia: testing-saucedemo.xlsx -> hoja 'Test Cases' -> TC-014
 */

WebUI.openBrowser('')
WebUI.navigateToUrl('https://www.saucedemo.com/')

WebUI.setText(findTestObject('Page_SauceDemo/Login/input_username'), 'locked_out_user')
WebUI.setEncryptedText(findTestObject('Page_SauceDemo/Login/input_password'), 'secret_sauce')
WebUI.click(findTestObject('Page_SauceDemo/Login/button_login'))

WebUI.verifyElementText(findTestObject('Page_SauceDemo/Login/label_error'),
    'Epic sadface: Sorry, this user has been locked out.')

WebUI.closeBrowser()
