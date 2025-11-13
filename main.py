import time
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup as bs
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def show_svg():

    driver = wd.Chrome()
    driver.get("https://iut.edupage.org/timetable/")

    wait = WebDriverWait(driver, 15)
    element = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "span[title='Classes']"))
    )

    element.click()

    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "dropDownPanel")))

    full = driver.find_element(By.CLASS_NAME, "dropDownPanel")
    lists = full.find_elements(By.CSS_SELECTOR, "li")
    lists[23].click()
    time.sleep(2)

    print("5 seconds")
    html_source = driver.page_source

    driver.quit()

    soup = bs(html_source, 'lxml')

    svg_tag = soup.find('svg')

    svg_str = str(svg_tag)
   
    svg_str = svg_str.replace(
        'style="position: absolute; left: 0px; top: 0px; direction: ltr; stroke: rgb(0, 0, 0); stroke-width: 0; fill: rgb(0, 0, 0);"',
        'style="position: relative; direction: ltr; stroke: rgb(0, 0, 0); stroke-width: 0; fill: rgb(0, 0, 0);"'
    )


    return render_template("index.html", svg_code = svg_str)

if __name__ == "__main__":
    app.run(debug=True)