from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.cart_button")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_cart_items(self):
        return [el.text for el in self.find_all(self.CART_ITEM_NAME)]

    def remove_first_product(self):
        self.click(self.REMOVE_BUTTON)

    def is_cart_empty(self):
        return len(self.driver.find_elements(*self.CART_ITEM)) == 0

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
