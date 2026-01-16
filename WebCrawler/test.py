import requests
import bs4
import smtplib
import time

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
url = 'https://www.uniqlo.com/us/en/products/E469341-000/00?colorDisplayCode=36&sizeDisplayCode=006&pldDisplayCode=000&utm_medium=social&utm_source=appshare'


def check_availability():
    page = requests.get(url, headers=headers)
    soup = bs4.BeautifulSoup(page.content, 'html.parser')
    a = soup.find(value='006')

    if 'unavailable' not in str(a):
        send_mail()


def send_mail():
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.ehlo()

    message = f'Subject: Size XL of "Combination Dress" is now available!\n\nLink: {url}'

    server.login('aidyn.bakhitbek@gmail.com', 'lwlr snms qrbf vtfb')
    server.sendmail('aidyn.bakhitbek@gmail.com', 'ansagan83@gmail.com', message)
    server.quit()


while True:
    check_availability()
    time.sleep(10800)
