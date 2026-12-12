from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ITEM_IMAGE = (By.CSS_SELECTOR, ".inventory_item_img img")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    RESET_APP_STATE = (By.ID, "reset_sidebar_link")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        return self.is_visible(self.INVENTORY_LIST)

    def get_products_count(self):
        return len(self.find_all(self.INVENTORY_LIST))

    def get_product_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAME)]

    def add_product_to_cart_by_name(self, product_name):
        # id derivado del nombre del producto, formato de SauceDemo: add-to-cart-<slug>
        slug = product_name.lower().replace(" ", "-")
        locator = (By.ID, f"add-to-cart-{slug}")
        self.click(locator)

    def get_cart_badge_count(self):
        return self.get_text(self.CART_BADGE) if self.is_visible(self.CART_BADGE) else "0"

    def open_cart(self):
        self.click(self.CART_LINK)

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def reset_app_state(self):
        self.click(self.RESET_APP_STATE)

    def logout(self):
        self.click(self.LOGOUT_LINK)
