"""Selenium-only scraping (no BeautifulSoup), following the class notebooks."""
import os
import shutil

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

GAARAAS_URL = "https://www.gaaraas.com/fr/users/dakar-auto?page={}"
DAKAR_URL = "https://dakar-auto.com/senegal/voitures-4?&page={}"
MAX_PAGES = {"Gaaraas": 100, "Dakar-Auto": 2780}

GAARAAS_CARD = "a.common-ad-card"
DAKAR_CARD = "div.listings-cards__list-item.mb-md-3.mb-3"


def make_driver():
    o = Options()
    for a in ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu",
              "--window-size=1400,1000"]:
        o.add_argument(a)
    for p in ("/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(p):
            o.binary_location = p
            break
    drv = shutil.which("chromedriver")
    return webdriver.Chrome(service=Service(drv) if drv else Service(), options=o)


def _t(el, css):
    try:
        return el.find_element(By.CSS_SELECTOR, css).text.strip()
    except Exception:
        return None


# ---------------- Gaaraas: everything is on the listing page ----------------
def _gaaraas(driver):
    out = []
    for c in driver.find_elements(By.CSS_SELECTOR, GAARAAS_CARD):
        try:
            parts = c.find_element(By.CSS_SELECTOR, "div.specification-section h4").get_attribute("title").strip().split()
            out.append({
                "model": " ".join(parts[2:]), "year": parts[0], "brand": parts[1],
                "price": _t(c, "span.price"),
                "mileage": (_t(c, "div.ad-vehicle-mileage div.value") or "").replace("KM", ""),
                "gearbox": _t(c, "div.transmission"), "region": _t(c, "div.location"),
            })
        except Exception:
            continue
    return out


# ------------- Dakar-Auto: collect the URLs, then open each listing -------------
def _dakar_listing(driver):
    """Scrape one listing page (same selectors as the class notebook)."""
    mod_bra_yr = driver.find_element(By.CSS_SELECTOR, "h1.listing-item__title").text.strip().split(" ")
    price = driver.find_element(By.CSS_SELECTOR, "h4.listing-item__price").text.strip().split()
    attrs = driver.find_elements(By.CSS_SELECTOR, "li.listing-item__attribute")
    mileage_parts = attrs[0].text.strip().split()
    category = driver.find_element(By.CSS_SELECTOR, "h5.listing-item__category").text.strip()
    return {
        "brand": mod_bra_yr[0],
        "model": " ".join(mod_bra_yr[1:-2]),
        "year": mod_bra_yr[-2],
        "condition": "New" if mileage_parts[0] == "0" else "Used",
        "price": " ".join(price[:-2]),
        "kms_driven": " ".join(mileage_parts[:-1]),
        "transmission": attrs[2].text.strip(),
        "fuel": attrs[3].text.strip(),
        "owner": driver.find_element(By.CSS_SELECTOR, "h4.listing-item-sidebar__author-name").text.strip(),
        "link_img": driver.find_element(
            By.CSS_SELECTOR, "div.listing-item__gallery .swiper-slide-active img").get_attribute("src"),
        "category": category.split("/")[-1],
    }


def _dakar_page(driver):
    urls = [c.find_element(By.TAG_NAME, "a").get_attribute("href")
            for c in driver.find_elements(By.CSS_SELECTOR, DAKAR_CARD)]
    rows = []
    for u in urls:
        try:
            driver.get(u)
            rows.append(_dakar_listing(driver))
        except Exception:
            pass
    return rows


def iter_pages(source, n_pages):
    """Yield (page_number, rows) for each page; stops early on an empty page."""
    dakar = source == "Dakar-Auto"
    url, card = (DAKAR_URL, DAKAR_CARD) if dakar else (GAARAAS_URL, GAARAAS_CARD)
    driver = make_driver()
    try:
        for p in range(1, n_pages + 1):
            driver.get(url.format(p))
            try:
                WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, card)))
            except Exception:
                yield p, []
                break
            if dakar:
                driver.implicitly_wait(2)
                yield p, _dakar_page(driver)
            else:
                yield p, _gaaraas(driver)
    finally:
        driver.quit()
