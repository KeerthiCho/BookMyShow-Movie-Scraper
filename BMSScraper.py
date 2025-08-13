from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Initialize the WebDriver
driver = webdriver.Chrome(executable_path='/path/to/chromedriver')

# Open BookMyShow
driver.get("https://in.bookmyshow.com/")

# Wait for the page to load
time.sleep(5)

# Locate and click on the city selection dropdown
city_dropdown = driver.find_element(By.CLASS_NAME, "sc-1gkfh8e-0")
city_dropdown.click()

# Wait for the city options to load
time.sleep(2)

# Select a city (e.g., Mumbai)
mumbai_option = driver.find_element(By.XPATH, "//span[text()='Mumbai']")
mumbai_option.click()

# Wait for the page to load
time.sleep(5)

# Extract movie details
movies = driver.find_elements(By.CLASS_NAME, "sc-1gkfh8e-0")
for movie in movies:
    title = movie.find_element(By.CLASS_NAME, "sc-1gkfh8e-0").text
    language = movie.find_element(By.CLASS_NAME, "sc-1gkfh8e-0").text
    rating = movie.find_element(By.CLASS_NAME, "sc-1gkfh8e-0").text
    booking_url = movie.find_element(By.CLASS_NAME, "sc-1gkfh8e-0").get_attribute("href")
    print(f"Title: {title}, Language: {language}, Rating: {rating}, Booking URL: {booking_url}")

# Close the WebDriver
driver.quit()
