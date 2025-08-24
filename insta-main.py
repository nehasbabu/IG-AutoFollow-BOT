from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
import os
from dotenv import load_dotenv
from selenium.webdriver.common.keys import Keys
load_dotenv(dotenv_path="./file.env")
EMAIL = os.getenv("ID")
PASSWORD = os.getenv("PASS")
SIMILAR_ACCOUNT="verma.abhay_"
URL = "https://www.instagram.com/"
chrome_option=webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)
class InstaFollower:
    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_option)
        self.driver.get(URL)
    def log(self):
        sleep(5)
        insta_id = self.driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[1]/div/label/input')
        insta_id.send_keys(EMAIL)
        password = self.driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div/div[1]/div[1]/div/section/main/article/div[2]/div[1]/div[2]/div/form/div[1]/div[2]/div/label/input')
        password.send_keys(PASSWORD, Keys.ENTER)
        sleep(7)
    def find_followers(self):
        sleep(5)
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/followers")
        sleep(8.2)
        # The xpath of the modal will change over time. Update yours accordingly.
        modal_xpath = "/html/body/div[6]/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[2]"
        modal = self.driver.find_element(by=By.XPATH, value=modal_xpath)
        for i in range(5):
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal)
            sleep(2)
    def follow(self):
        followers = self.driver.find_elements(By.CSS_SELECTOR, value='._aano button')
        for i in followers:
            try:
                i.click()
                sleep(2)
            except ElementClickInterceptedException:
                cancel = self.driver.find_element(by=By.XPATH, value="//button[contains(text(), 'Cancel')]")
                cancel.click()
insta=InstaFollower()
insta.log()
insta.find_followers()
insta.follow()
