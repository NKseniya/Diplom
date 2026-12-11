from dotenv import load_dotenv
import os

load_dotenv(".env")

token= os.getenv("TOKEN")
if not token:
    raise ValueError("В .env файле не заполнен Токен ключ")

base_url  = os.getenv("API_URL")
if not base_url:
    raise ValueError("В .env файле не заполнен base_url")

login= os.getenv("YOUGILE_EMAIL")
if not login:
    raise ValueError("В .env файле не заполнен Логен")

password= os.getenv("YOUGILE_PASSWORD")
if not password:
    raise ValueError("В .env файле не заполнен Пароль")
