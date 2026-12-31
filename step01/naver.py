# 네이버 검색 API 예제 - 블로그 검색
import os
import sys
import json
import urllib.request
client_id = "5ZVSY6k06TO2UNTdua0g"
client_secret = "qDGN8j9CQl"
encText = urllib.parse.quote("SK 하이닉스")
url = "https://openapi.naver.com/v1/search/blog?query=" + encText # JSON 결과
# url = "https://openapi.naver.com/v1/search/blog.xml?query=" + encText # XML 결과
request = urllib.request.Request(url)
request.add_header("X-Naver-Client-Id",client_id)
request.add_header("X-Naver-Client-Secret",client_secret)
response = urllib.request.urlopen(request)
rescode = response.getcode()
title_list = []
if(rescode==200):
    response_body = response.read()
    data = json.loads(response_body.decode("utf-8"))
    print(type(data))
    print(data)
    print(response_body)
    print(response_body.decode('utf-8'))
    if data.get("items"):
        first_title = data["items"][0]
        title_list.append(first_title)
    print(title_list)
else:
    print("Error Code:" + rescode)
