import pandas as pd
import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By
import undetected_chromedriver as uc
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
import random


def init_driver():
    options = uc.ChromeOptions()
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")
    driver = uc.Chrome(options=options,version_main=144)
    return driver


def get_reviews(driver, url, max_reviews=1000):
    driver.get(url)
    time.sleep(21)  # Initiale Wartezeit, in dieser Zeit im Browser den Filter auf "deutsch" stellen
    reviews = []
    while len(reviews) < max_reviews:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(random.uniform(2, 6))
        review_elements = driver.find_elements(By.CLASS_NAME, 'Formatted')  
        for elem in review_elements:
            if len(reviews) >= max_reviews:
                break
            review_text = elem.text
            reviews.append(review_text)

        try:
            wait = WebDriverWait(driver, 10)
            button = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[.//span[@data-testid='loadMore' and contains(., 'Show more reviews')]]")))

            driver.execute_script("arguments[0].click();", button)

        except Exception as e:
            print("Button nicht mehr vorhanden → Schleife beendet")
            break
        time.sleep(random.uniform(2, 6))  # Random Wartezeit um menschliches Verhalten zu imitieren

    return reviews



def save_reviews_to_csv(reviews, filename):
    df = pd.DataFrame(reviews, columns=['Review'])
    df.to_csv(filename, index=False)

if __name__ == "__main__":
    url = "https://www.goodreads.com/book/show/17690/reviews?reviewFilters=eyJhZnRlciI6Ik1USTVNVEVzTVRRMU5Ea3pNemt5TXpBd01BIn0%3D"  # link anpassen an das gewünschte Buch
    driver = init_driver()
    try:
        reviews = get_reviews(driver, url, max_reviews=1000)
        save_reviews_to_csv(reviews, "reviews.csv")
    finally:
        driver.quit()
