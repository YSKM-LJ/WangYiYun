import requests
import execjs

with open('./encSeckey.js', 'r') as f:
    ctx = execjs.compile(f.read())
    par = ctx.call('get_encSeckey')

headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/x-www-form-urlencoded",
    "origin": "https://music.163.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://music.163.com/playlist?id=577991289",
    "sec-ch-ua": "\"Google Chrome\";v=\"149\", \"Chromium\";v=\"149\", \"Not)A;Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
}
url = "https://music.163.com/weapi/comment/resource/comments/get"
params = {
    "csrf_token": "94e548d37b825a476633aa4a8522380e"
}
data = {
    "params": par['params'],
    "encSecKey": par['encSecKey'],
}
response = requests.post(url, headers=headers, params=params, data=data)

print(response.text)
print(response)