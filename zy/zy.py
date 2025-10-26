from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
from lxml import etree

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/58.0.3029.110 Safari/537.36'
}


def fetch_url(url):
    response = requests.get(url, headers=headers)
    return response


urls = ["https://www.zyctd.com/jiage/1-0-0-{}.html".format(i) for i in range(1, 123)]


def zy_():
    zy_list = []
    zy_url_list = []
    with ThreadPoolExecutor(max_workers=10) as executor:
        future_to_url = {executor.submit(fetch_url, url): url for url in urls}
        for future in as_completed(future_to_url):
            url = future_to_url[future]
            try:
                response = future.result()
                if response.status_code == 200:
                    print(f'{response.status_code} - {url}')
                    select = etree.HTML(response.text)
                    zy_name = select.xpath("//table/tbody/tr/td[1]/a/text()")
                    Market = select.xpath("//table/tbody/tr/td[3]/text()")
                    price = select.xpath("//table/tbody/tr/td[4]/text()")
                    Weekly_fluctuations = select.xpath("//table/tbody/tr/td[6]/text()")
                    zy_url = select.xpath("//table/tbody/tr/td[1]/a/@href")
                    for i in range(len(zy_name)):
                        zy_list.append([zy_name[i], Market[i], price[i], Weekly_fluctuations[i]])
                        zy_url_list.append(zy_url[i])
                else:
                    print(f'{response.status_code} - {url}请求失败重新请求')
                    response = future.result()
                    if response.status_code == 200:
                        print(f'{response.status_code} - {url}')
                        select = etree.HTML(response.text)
                        zy_name = select.xpath("//table/tbody/tr/td[1]/a/text()")
                        Market = select.xpath("//table/tbody/tr/td[3]/text()")
                        price = select.xpath("//table/tbody/tr/td[4]/text()")
                        Weekly_fluctuations = select.xpath("//table/tbody/tr/td[6]/text()")
                        zy_url = select.xpath("//table/tbody/tr/td[1]/a/@href")
                        for i in range(len(zy_name)):
                            zy_list.append([zy_name[i], Market[i], float(price[i].replace(" ", "")), Weekly_fluctuations[i]])
                            zy_url_list.append(zy_url[i])
                    else:
                        print(f'{response.status_code} - {url}请求失败')

            except:
                print(f"{url}抓取完成!")
    return zy_list, zy_url_list


# zy_list, zy_url_list = zy_()
# print(zy_list)


def remove_duplicates(lst):
    seen = set()
    unique_list = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            unique_list.append(item)
    return unique_list


def zy_new():
    zy_name_list = []
    by_name_list = []
    production_list = []
    areas_list = []
    zy_name, zy_url_list = zy_()
    zy_url_lists = remove_duplicates(zy_url_list)
    with ThreadPoolExecutor(max_workers=10) as executor:
        future_to_url = {executor.submit(fetch_url, "https:" + url): url for url in zy_url_lists}
        for future in as_completed(future_to_url):
            url = future_to_url[future]
            print(url)
            try:
                response = future.result()
                if response.status_code == 200:
                    print(f'{response.status_code} - {url}')
                    select = etree.HTML(response.text)
                    zy_name = select.xpath("//ul/li[1]/span[2]/text()")
                    by_name = select.xpath("//ul/li[2]/span[2]/a/text()")
                    production = select.xpath("//ul/li[3]/span[2]/a/text()")
                    areas = select.xpath("//ul/li[4]/span[2]/a/text()")
                    print(zy_name, by_name, production, areas)
                    zy_name_list.append(zy_name[0])
                    by_name_list.append(by_name[0])
                    production_list.append(production[0])
                    areas_list.append(areas[0])
                else:
                    print(f'{response.status_code} - {url}请求失败重新请求')
                    if response.status_code == 200:
                        print(f'{response.status_code} - {url}')
                        select = etree.HTML(response.text)
                        zy_name = select.xpath("//ul/li[1]/span[2]/text()")
                        by_name = select.xpath("//ul/li[2]/span[2]/a/text()")
                        production = select.xpath("//ul/li[3]/span[2]/a/text()")
                        areas = select.xpath("//ul/li[4]/span[2]/a/text()")
                        zy_name_list.append(zy_name[0])
                        by_name_list.append(by_name[0])
                        production_list.append(production[0])
                        areas_list.append(areas[0])
                    else:
                        print(f'{response.status_code} - {url}请求失败')
            except:
                print(f"{url}抓取完成!")

    return zy_name_list, by_name_list, production_list, areas_list

# zy_name_list, by_name_list, production_list, areas_list = zy_new()
# print(zy_name_list)
# print(by_name_list)
# print(production_list)
# print(areas_list)
