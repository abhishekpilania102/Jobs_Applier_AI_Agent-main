from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import logging

logger = logging.getLogger(__name__)

def chrome_browser_options():
    logger.debug("Setting Chrome browser options")
    chrome_options = Options()

    # Specify Chrome binary path explicitly for macOS
    chrome_options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

    # Common headless and safety arguments
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--incognito")

    logger.debug("Using Chrome in incognito mode")
    return chrome_options


def init_browser():
    logger.debug("Initializing Chrome browser")
    try:
        chrome_options = chrome_browser_options()
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        return driver
    except Exception as e:
        logger.error(f"Failed to initialize browser: {e}")
        raise RuntimeError(f"Failed to initialize browser: {e}")

def HTML_to_PDF(html_path: str, pdf_path: str):
    """
    Converts an HTML file to a PDF using Chrome headless mode.
    """
    logger.debug(f"Converting HTML to PDF from {html_path} to {pdf_path}")

    try:
        from selenium.webdriver.common.by import By
        import time

        driver = init_browser()
        driver.get(f"file://{html_path}")
        time.sleep(2)  # Let the page load fully

        with open(pdf_path, "wb") as f:
            result = driver.execute_cdp_cmd("Page.printToPDF", {
                "printBackground": True,
                "preferCSSPageSize": True,
            })
            f.write(bytes.fromhex(result["data"]))

        driver.quit()
        logger.info(f"PDF saved successfully at {pdf_path}")

    except Exception as e:
        logger.error(f"Failed to convert HTML to PDF: {e}")
        raise RuntimeError(f"Failed to convert HTML to PDF: {e}")        