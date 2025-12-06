# login_page.py

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class Login:
    def __init__(self, driver):
        # store the driver that was created somewhere else
        self.driver = driver

        # similar to FluentWait in Java
        self.wait = WebDriverWait(
            driver,
            timeout=15,        # 15 seconds
            poll_frequency=0.3  # 300 ms
        )

        # ===== Locators =====
        self.app_loaded_marker = (
            AppiumBy.XPATH,
            '//android.widget.TextView[@text="QATestApp"]'
        )

        self.email_field = (
            AppiumBy.XPATH,
            '//android.widget.EditText[@resource-id="com.qatestapp:id/emailTextField1"]'
        )

        self.password_field = (
            AppiumBy.XPATH,
            '//android.widget.EditText[@resource-id="com.qatestapp:id/passwordTextField"]'
        )

        self.login_button = (
            AppiumBy.XPATH,
            '//android.widget.Button[@resource-id="com.qatestapp:id/LoginButton"]'
        )

        self.registration_title = (
            AppiumBy.XPATH,
            '//android.widget.TextView[@text="RegistrationScreen"]'
        )

    # ===== Helper =====
    def _find(self, locator):
        """Wait for element and return it."""
        by, value = locator
        return self.wait.until(lambda d: d.find_element(by, value))

    # ===== Actions / checks =====
    def is_app_loaded(self) -> bool:
        try:
            return self._find(self.app_loaded_marker).is_displayed()
        except TimeoutException:
            return False

    def type_email(self, email: str):
        e = self._find(self.email_field)
        e.clear()
        e.send_keys(email)
        return self          # allows chaining

    def type_password(self, password: str):
        e = self._find(self.password_field)
        e.clear()
        e.send_keys(password)
        return self          # allows chaining

    def tap_login(self):
        self._find(self.login_button).click()

    def is_registration_screen_shown(self) -> bool:
        try:
            return self._find(self.registration_title).is_displayed()
        except TimeoutException:
            return False

    def login_as(self, email: str, password: str) -> bool:
        self.type_email(email)
        self.type_password(password)
        self.tap_login()
        return self.is_registration_screen_shown()
