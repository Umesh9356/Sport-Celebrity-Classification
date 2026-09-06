from selenium import webdriver
from selenium.webdriver.common.by import By
import time, os, requests
from urllib.parse import quote_plus

SAVE_DIR = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\example"
celebrity_list = ["Sachin Tendulkar","Lionel Messi","Ronaldo","Akshay Kumar"]

def download_data(save_dir, celeb_list):
    SCROLL_TIMES = 5

    for celebrity in celeb_list:
        print(f"\nStarting: {celebrity}") 
        celebrity_folder = os.path.join(save_dir, celebrity.replace(" ", "_"))
        os.makedirs(celebrity_folder, exist_ok=True)

        keywords = [
            f"{celebrity} face",
            f"{celebrity} close up",
            f"{celebrity} HD face",
            f"{celebrity} profile photo"
        ]

        for key in keywords:
            print(f"  Searching: {key}")
            query = quote_plus(key)
            URL = f"https://in.images.search.yahoo.com/search/images?p={query}"

            driver = webdriver.Chrome()
            try:
                driver.get(URL)
                time.sleep(3)

                for _ in range(SCROLL_TIMES):
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)

                    buttons = driver.find_elements(By.TAG_NAME, "button")
                    for btn in buttons:
                        try:
                            if "show more images" in btn.text.lower() or "more-res" in (btn.get_attribute("class") or ""):
                                btn.click()
                                print("    Clicked: Show More Images")
                                time.sleep(2)
                                break
                        except:
                            pass

                imgs = driver.find_elements(By.TAG_NAME, "img")
                count = len(os.listdir(celebrity_folder))  

                for img in imgs:
                    src = img.get_attribute("src")
                    if src and src.startswith("http"):
                        try:
                            img_data = requests.get(src, timeout=5).content
                            with open(os.path.join(celebrity_folder, f"img_{count}.jpg"), "wb") as f:
                                f.write(img_data)
                            count += 1
                        except:
                            pass

                print(f"  Total images so far for {celebrity}: {count}")

            finally:
                driver.quit()
                time.sleep(3)

download_data(SAVE_DIR, celebrity_list)
