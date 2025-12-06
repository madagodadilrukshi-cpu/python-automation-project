from appium import webdriver
from appium.options.android import UiAutomator2Options


class newDriverSetup:
    # shared driver instance
    driver = None

    @classmethod1
    def init_driver(cls):
        """Start Appium driver with capabilities."""
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.udid = "62da9a3"
        options.app_package = "com.qatestapp"
        options.app_activity = "com.qatestapp.SignIn"
        options.no_reset = True

        cls.driver = webdriver.Remote(
            command_executor="http://127.0.0.1:4723",
            options=options,
        )
        print("Driver started")
        return cls.driver

    @classmethod2
    def get_driver(cls):
        """Return the shared driver (start it if needed)."""
        if cls.driver is None:
            cls.init_driver()
        return cls.driver

    @classmethod3
    def quit_driver(cls):
        """Quit Appium driver."""
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None
            print("Driver closed!!!")
