import smtplib
import time

import bs4
import requests

file_1 = open('links.txt', 'r')
file_2 = open('prices.txt', 'r')
file_3 = open('titles_id.txt', 'r')
file_4 = open('prices_id.txt', 'r')
file_5 = open('email_addresses.txt', 'r')

links = file_1.readlines()
prices = file_2.readlines()
titles_id = file_3.readlines()
prices_id = file_4.readlines()
email_addresses = file_5.readlines()

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}


def check_price(url, wanted_price, title_id, price_id, email_address):
    page = requests.get(url, headers=headers)
    soup = bs4.BeautifulSoup(page.content, 'html.parser')
    title = soup.find(id=title_id).get_text().strip()
    price = int(soup.find(id=price_id).get_text()[1:])

    if price < wanted_price:
        send_mail(url, title, price, wanted_price, email_address)

    return None


def check_availability():
    pass


def send_mail(url, title, price, wanted_price, email_address):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.ehlo()

    message = f'Subject: Price of "{title}" has decreased!\n\nNew price: ${price}\nWanted price: ${wanted_price}\nLink: {url}'

    server.login('senderemailadress', 'onetimelogincode')
    server.sendmail('senderemailadress', email_address, message)
    server.quit()

    return True


while True:
    for i in range(0, len(links)):
        check_price(links[i], int(prices[i]), titles_id[i], prices_id[i], email_addresses[i])
    time.sleep(10800)
