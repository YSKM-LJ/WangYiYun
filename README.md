# 网易云音乐评论爬虫

通过复现网易云音乐前端加密逻辑（AES + RSA），调用 `weapi` 内部接口获取歌单评论数据。

## 项目结构

```
├── main.py          # Python 入口，发起 HTTP 请求
└── encSeckey.js     # JavaScript 加密库 + 密钥生成
```

## 加密原理

网易云音乐的 `weapi` 接口要求对请求体进行**双重 AES 加密 + RSA 加密**：

1. **params 参数**：对 JSON 请求体进行两层 AES-CBC 加密
   - 第一层：使用固定密钥 `0CoJUm6Qyw8W8jud`
   - 第二层：使用随机生成的 16 位字符串
2. **encSecKey 参数**：使用 RSA 公钥对随机 AES 密钥加密

本项目直接复用前端原始 JavaScript 加密逻辑，通过 PyExecJS 桥接 Python 与 JS 运行时。

## 环境依赖

- Python 3.x
- Node.js（PyExecJS 运行时）
- 以下 Python 包：

```bash
pip install requests PyExecJS
```

## 运行方式

```bash
python main.py
```

## 接口说明

- **接口地址**：`https://music.163.com/weapi/comment/resource/comments/get`
- **请求方式**：POST
- **当前目标**：歌单 `577991289` 的评论数据
- **分页**：可在 `encSeckey.js` 的 `get_encSeckey` 函数中调整 `pageNo` 和 `cursor` 参数

## 已知限制

- 硬编码的 CSRF token 和会话相关值可能过期
- 未管理浏览器 Cookie/会话，部分接口可能需要登录态
- 当前加密逻辑可复用于其他 `weapi` 接口
