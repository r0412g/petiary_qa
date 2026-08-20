import allure
import pytest

from e2e.pages.intro_page import IntroPage
from e2e.pages.home_page import HomePage

pytestmark = pytest.mark.smoke

@allure.feature("App Intro Flow")
class TestIntroAndOnboarding:

    # def test_00_app_can_launch(driver):
    #     assert driver.session_id is not None

    @allure.story("First Launch")
    @allure.title("Verify launching the app for the first time goes to intro page")
    def test_01_first_launch_goes_to_intro(self, driver, fresh_install):
        with allure.step("Check if currently on Intro page"):
            IntroPage(driver).wait_loaded_intro_page()


    @allure.story("Intro Navigation")
    @allure.title("Verify tapping next goes forward in intro screens") 
    def test_02_intro_next_goes_forward(self, driver, fresh_install):
        with allure.step("Tap next and verify navigation to type and breed selection page"):
            IntroPage(driver)\
            .wait_loaded_intro_page()\
            .tap_next()\
            .wait_loaded_select_type_and_breed_page()


    @allure.story("Pet Setup")
    @allure.title("Verify selecting pet type: Rabbit")
    def test_03_select_pet_type_rabbit(self, driver, fresh_install):
        with allure.step("Select rabbit pet type"):
            intro = (
                IntroPage(driver)
                .wait_loaded_intro_page()
                .tap_next()
                .select_pet_type_rabbit()
            )


    @allure.story("Pet Setup")
    @allure.title("Verify selecting pet breed: Dutch")
    def test_04_select_pet_breed_dutch(self, driver, fresh_install):
        with allure.step("Select rabbit and choose Dutch breed"):
            intro = (
                IntroPage(driver)
                .wait_loaded_intro_page()
                .tap_next()
                .select_pet_type_rabbit()
                .select_pet_breed_dutch()
            )


    @allure.story("Complete Onboarding")
    @allure.title("Verify completing setup successfully navigates to Home page")
    def test_05_finish_goes_to_home(self, driver, fresh_install):
        with allure.step("Complete the intro flow"):
            home = (
                IntroPage(driver)
                    .wait_loaded_intro_page()
                    .tap_next()
                    .tap_next()
                    .tap_finish()
            )
            with allure.step("Confirm landing on Home page"):
                home.wait_loaded_home_page()

    # def test_06_reopen_stays_on_home(driver, fresh_install, relaunch):
    #     home = (IntroPage(driver)
    #             .wait_loaded_intro_page()
    #             .tap_next()
    #             .tap_next()
    #             .tap_finish())
    #     home.wait_loaded_home_page()
    #
    #     # reopen app (didn't clean cache and data storage)
    #     relaunch
    #     HomePage.wait_loaded_home_page()