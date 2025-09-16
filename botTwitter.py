from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from dotenv import load_dotenv
import os

load_dotenv()


options = Options()
options.add_experimental_option("detach", True)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument("--headless")

direct= webdriver.Chrome(options=options)
direct.get("https://x.com/")

login_btn = WebDriverWait(direct, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='loginButton']"))
)
login_btn.click()

WebDriverWait(direct, 10).until(
    EC.url_contains("/login")
) 
login_input = WebDriverWait(direct, 10).until(
    EC.presence_of_element_located((By.NAME, "text"))
)

# Digita o usuário
login_input.send_keys(os.getenv("EMAIL"))
login_input.send_keys(Keys.RETURN)

ver_input = WebDriverWait(direct, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='ocfEnterTextTextInput']"))
)

ver_input.send_keys(os.getenv("USER"))
ver_input.send_keys(Keys.RETURN)
pass_input = WebDriverWait(direct,10).until(
    EC.presence_of_element_located((By.NAME, "password"))
)
pass_input.send_keys(os.getenv("PSSWRD"))
pass_input.send_keys(Keys.RETURN)

tt_test = WebDriverWait(direct,10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "public-DraftStyleDefault-block"))
)

tt_test.send_keys("Teste ssegundo plano!!!")
sleep(5)

btn_test = WebDriverWait(direct, 10).until(
     EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='tweetButtonInline']"))
)

btn_test.click()

