from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class LessonsPage:
    def __init__(self,driver):
        self.driver = driver
        self.btn_lessons = (By.CSS_SELECTOR, "#tabbar > div > div.tab-header > div.tab-header__wrapper > div:nth-child(2)")
        self.btn_back = (By.CSS_SELECTOR,"#app > div > div.videolesson > div > div.p10 > div.no-data > div.no-data__actions > div")

    def click_btn_lesson(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.btn_lessons))