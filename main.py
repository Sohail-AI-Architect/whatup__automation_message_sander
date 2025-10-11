import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_driver():
    chrome_options = Options()
    chrome_options.add_argument("user-data-dir=C:/Saddam_Tech_whatsapp_session")
    chrome_options.add_argument("--profile-directory=Default")
    chrome_options.add_experimental_option("detach", True)
    return webdriver.Chrome(options=chrome_options)


def send_whatsapp(data_file_excel):
    df = pd.read_excel(data_file_excel, dtype={"Phone": str})
    driver = get_driver()
    driver.get("https://web.whatsapp.com")

    input("📱 Scan QR Code (only first time) and press Enter...")

    for index, row in df.iterrows():
        name = row["Name"]
        contact = row["Phone"]
        message = row["Message"]

        formatted_message = message.replace("\n", "%0A")
        whatsapp_url = f"https://web.whatsapp.com/send?phone={contact}&text={formatted_message}"
        driver.get(whatsapp_url)

        try:
            # ✅ Wait for message box to appear
            input_box = WebDriverWait(driver, 30).until(
                EC.element_to_be_clickable((By.XPATH, "//div[@role='textbox'][@contenteditable='true']"))
            )
            time.sleep(2)
            input_box.send_keys(Keys.ENTER)
            print(f"✅ {index + 1} - Message sent to {name} ({contact})")
        except Exception as e:
            print(f"❌ Failed to send to {name} ({contact}) - {e}")

        time.sleep(4)

    print("\n🎉 All messages sent successfully!")
    driver.quit()


if __name__ == "__main__":
    excel_path = r"contacts.xlsx"
    send_whatsapp(excel_path)
