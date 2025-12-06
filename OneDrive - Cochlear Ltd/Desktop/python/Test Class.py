import pytest
from driver_setup import DriverSetup
from login_page import Login


@pytest.fixture(scope="class")
def setup(request):
    """Initialize driver and page objects."""

    # Start Appium driver
    DriverSetup.init_driver()
    driver = DriverSetup.get_driver()

    # Create Login page object
    login = Login(driver)

    # Attach to test class
    request.cls.driver = driver
    request.cls.login = login

    yield

    # Quit driver after tests
    DriverSetup.quit_driver()


@pytest.mark.usefixtures("setup")
class TestLoginFlow:

    def test_login_flow_should_reach_registration_screen(self):
        # Assert app loaded
        assert self.login.is_app_loaded(), "App did not show QATestApp home screen."

        # Perform login
        reached_registration = self.login.login_as(
            "helloworld@gmail.com", "testing1234")

        # Assert login success
        assert reached_registration, "Registration screen did not appear after login."
