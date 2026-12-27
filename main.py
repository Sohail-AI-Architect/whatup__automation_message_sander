"""Preview by default. Only --send opens WhatsApp Web."""
import argparse
import os
from pathlib import Path
import re
from urllib.parse import urlencode


def message_url(number, message):
    phone = str(number).strip().removeprefix("+")
    if not re.fullmatch(r"[1-9][0-9]{7,14}", phone) or not str(message).strip():
        raise ValueError("Check the international phone number and message")
    return "https://web.whatsapp.com/send?" + urlencode({"phone": phone, "text": message})


def send_whatsapp(workbook, profile):
    import pandas as pd
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.support import expected_conditions as ec
    from selenium.webdriver.support.ui import WebDriverWait

    rows = pd.read_excel(workbook, dtype=str, keep_default_na=False)
    urls = [message_url(row.Phone, row.Message) for row in rows.itertuples()]
    if input(f"Send {len(urls)} reviewed messages? Type SEND to confirm ").strip() != "SEND":
        return
    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={Path(profile).expanduser().resolve()}")
    with webdriver.Chrome(options=options) as driver:
        driver.get("https://web.whatsapp.com")
        input("Sign in, then press Enter to continue ")
        for url in urls:
            driver.get(url)
            box = WebDriverWait(driver, 30).until(ec.element_to_be_clickable(
                (By.CSS_SELECTOR, 'footer [role="textbox"][contenteditable="true"]')
            ))
            box.send_keys(Keys.ENTER)
            WebDriverWait(driver, 15).until(lambda _: not box.text.strip())


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--send", action="store_true")
    parser.add_argument("--workbook", default="contacts.xlsx")
    parser.add_argument("--profile", default=os.getenv("WHATSAPP_PROFILE") or ".whatsapp-profile")
    args = parser.parse_args(argv)
    if not args.send:
        print("Preview only · Sample recipient · Hello from the offline demo")
        return
    send_whatsapp(args.workbook, args.profile)


if __name__ == "__main__":
    main()
