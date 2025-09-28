from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

service = Service(executable_path= ChromeDriverManager().install())
driver = webdriver.Chrome(service = service)

driver.get('https://shop.hyundai.com/events/45227')
page = driver.page_source
hyundai = BeautifulSoup(page, 'html.parser')

product = hyundai.find_all('div', {'class':'pc-product-01-temp-name'})
price = hyundai.find_all('div', {'class':'final-price'})

"""
for list in product: // find_all, 1개보다 많은 리스트라서 for문으로 출력 테스트
    print(list.text)  

for list in price: // find_all, 1개보다 많은 리스트라서 for문으로 출력 테스트
    print(list.text)

print(len(product)) // 개수 일치하는지 확인 출력
print(len(price)) // 개수 일치하는지 확인 출력
"""

for no in range(len(product)):
    print(str(no+1) + "위 : " + product[no].text + " / " + price[no].text)

# product에 길이까지 상품 + 가격 출력
