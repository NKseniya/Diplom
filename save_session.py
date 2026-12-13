from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import json, os

options = Options()
# Для отладки лучше без headless, чтобы ты видел вход
driver = webdriver.Chrome(options=options)
driver.get("https://ru.yougile.com/team")

print("!!! ВОЙДИ В УЧЁТНУЮ ЗАПИСЬ ВРУЧНУЮ В ЭТОМ ОКНЕ БРАУЗЕРА !!!")
print("После успешного входа и появления доски нажми Enter здесь, чтобы сохранить сессию...")
input()

# Сохраняем cookies
cookies = driver.get_cookies()
with open("session_cookies.json", "w", encoding="utf-8") as f:
    json.dump(cookies, f)

# Сохраняем localStorage
local_storage = driver.execute_script("return Object.assign({}, window.localStorage);")
with open("session_local.json", "w", encoding="utf-8") as f:
    json.dump(local_storage, f)

driver.quit()
print("Сессия сохранена в session_cookies.json и session_local.json")
