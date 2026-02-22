import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def search_google_images(keyword, scroll_times=5):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    search_url = f"https://www.google.com/search?tbm=isch&q={keyword}"
    driver.get(search_url)

    image_urls = set()

    for _ in range(scroll_times):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

    images = driver.find_elements(By.CSS_SELECTOR, "img")

    for img in images:
        src = img.get_attribute("src")
        if src and src.startswith("http"):
            image_urls.add(src)

    driver.quit()
    return list(image_urls)