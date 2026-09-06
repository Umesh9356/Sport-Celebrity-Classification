# # from icrawler.builtin import GoogleImageCrawler

# # crawler = GoogleImageCrawler(storage={"root_dir": r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset\virat"})

# # crawler.crawl(keyword="Virat Kohli face", max_num=200)


# # from icrawler.builtin import GoogleImageCrawler

# # crawler = GoogleImageCrawler(
# #     storage={"root_dir": r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset\virat"},
# #     feeder_threads=1,
# #     parser_threads=1,
# #     downloader_threads=1
# # )

# # crawler.crawl(keyword="Virat Kohli face", max_num=200)

# # from icrawler.builtin import BingImageCrawler

# # crawler = BingImageCrawler(storage={"root_dir": r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset\virat"})
# # crawler.crawl(keyword="Virat Kohli face",max_num=2000)


# from icrawler.builtin import BingImageCrawler
# import os

# save_path = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset\virat"

# os.makedirs(save_path, exist_ok=True)
# keywords = [
#     "Virat Kohli portrait",
#     "Virat Kohli close up",
#     "Virat Kohli HD face",
#     "Virat Kohli profile photo"
# ]
# crawler = BingImageCrawler(
#     storage={"root_dir": save_path},
#     downloader_threads=1   # safer, less blocking
# )

# for i, key in enumerate(keywords):
#     path = os.path.join(save_path, f"batch_{i}")
#     os.makedirs(path, exist_ok=True)
    
#     crawler = BingImageCrawler(
#         storage={"root_dir": path},
#         downloader_threads=1
#     )
#     crawler.crawl(keyword=key, max_num=150) 





# from icrawler.builtin import BingImageCrawler
# import os
# path_list = ["Rohit_sharma","Virat_Kohli","Sunil_Chetri","Ronaldo","Allu_Arjun"]

# for path in path_list:
#     base = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset"
#     save_path = os.path.join(base,path)
#     os.makedirs(save_path, exist_ok=True)

#     crawler = BingImageCrawler(
#         storage={"root_dir": save_path},
#         downloader_threads=1
#     )
#     celebrity_name = path.split("_")
#     name = " ".join(celebrity_name)
    
    

#     keywords = [
#         f"{name} face",
#         f"{name} portrait",
#         f"{name} close up",
#         f"{name} HD face",
#         f"{name} profile photo"
#     ]

#     for key in keywords:
#         crawler.crawl(keyword=key, max_num=200)




#using seleniam

from selenium import webdriver
from selenium.webdriver.common.by import By
import time, os, requests

# ---- SETTINGS ----

#SAVE_DIR = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\model\dataset"
SAVE_DIR = r"C:\Users\umesh\OneDrive\Desktop\Data_Science\Data Science Projects\Sports Celebrity Image Classification\example"
celebrity_list = ["Rohit Sharma","Virat Kohli","MS Dhoni","Sachine Tendulkar","Lionel Messi","Ronaldo","Akshay Kumar"]
# ------------------
def download_data(SAVE_DIR,celebrity_list):
    SCROLL_TIMES = 20
    try:

        for celebrity in celebrity_list:
            celebrity_folder_path = os.path.join(SAVE_DIR,celebrity)
            if not os.path.exists(celebrity_folder_path):
                os.mkdir(celebrity_folder_path)
            URL = f"https://in.images.search.yahoo.com/search/images;_ylt=AwrKBZzotmlpFQIAoTq7HAx.;_ylu=Y29sbwNzZzMEcG9zAzEEdnRpZAMEc2VjA3BpdnM-?p={celebrity}+images&fr2=piv-web&type=E211IN1510G0&fr=mcafee"

            #os.makedirs(SAVE_DIR, exist_ok=True)
            try:
                driver = webdriver.Chrome()
                driver.get(URL)
                time.sleep(3)
                # Auto scroll
                for _ in range(SCROLL_TIMES):
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(2)

                    buttons = driver.find_elements(By.TAG_NAME, "button")
                    for btn in buttons:
                        try:
                            if "show more images" in btn.text.lower() or "more-res" in (btn.get_attribute("class") or ""):
                                btn.click()
                                print("Clicked: Show More Images")
                                time.sleep(2)
                                break
                        except:
                            pass
           
                imgs = driver.find_elements(By.TAG_NAME, "img")
                count = 0
                for img in imgs:
                    src = img.get_attribute("src")
                    if src and src.startswith("http"):
                        try:
                            img_data = requests.get(src, timeout=5).content
                            with open(os.path.join(celebrity_folder_path, f"img_{count}.jpg"), "wb") as f:
                                f.write(img_data)
                            count += 1
                        except:
                            pass

                driver.quit()
                print("Downloaded:")
                time.sleep(4)
            except:
                print("Driver Error Occured !!!!!!!")
    except:
        print("Some Error Occured !!!!!!!!!!!!")

download_data(SAVE_DIR, celebrity_list)