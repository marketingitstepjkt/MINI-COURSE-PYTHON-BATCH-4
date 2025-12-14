# 1. Import library yang dibutuhkan
import time

from openpyxl import load_workbook
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 2. Handle file excel
file_excel = load_workbook(filename="D:\Mini Course Python Batch 4\Day 2\data.xlsx")

sheet_range = file_excel["Sheet1"]

# 3. Setup browser
driver = webdriver.Chrome()

driver.get("https://demoqa.com/webtables")
driver.maximize_window()

# Tunggu semua element ke reload / muncul
driver.implicitly_wait(10)

# 4. Mulai input data dengan fungsi while
baris = 2

while baris <= len(sheet_range["A"]):
    first_name = sheet_range["A" + str(baris)].value
    last_name = sheet_range["B" + str(baris)].value
    email = sheet_range["C" + str(baris)].value
    age = sheet_range["D" + str(baris)].value
    salary = sheet_range["E" + str(baris)].value
    department = sheet_range["F" + str(baris)].value

    # 5. Handle element dalam website
    add_button = driver.find_element(By.ID, "addNewRecordButton")
    add_button.click()

    # Check kondisi modal muncul
    try:
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "registration-form-modal")))

        # Input data
        driver.find_element(By.ID, "firstName").send_keys(first_name)
        driver.find_element(By.ID, "lastName").send_keys(last_name)
        driver.find_element(By.ID, "userEmail").send_keys(email)
        driver.find_element(By.ID, "age").send_keys(age)
        driver.find_element(By.ID, "salary").send_keys(salary)
        driver.find_element(By.ID, "department").send_keys(department)
        driver.find_element(By.ID, "submit").click()

    except TimeoutException:
        print("Website error")
        pass

    time.sleep(1)

    print(f"Data ke {baris} dengan nama {first_name} sudah terinput")
    baris = baris + 1

# 6. Selesai
print("Data sudah terinput semua, terimakasih")