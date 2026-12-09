---
title: 天地伟业Easy7 uploadLedImage 文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 天地伟业
product: 天地伟业Easy7
published: '2026-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dHNQdkoqISOwPTgfBpjbaQ0eJ6Jc761f2Rn3z85neqImDoZLXNJqTby5B7Sv4flbdJAQW1eINxZEtcABiH5YaAojPdIX7wHPpo4X5YTQ
references:
- https://mrxn.net/jswz/easy7-rest-file-uploadLedImage-rce.html
- https://ddpoc.com/DVB-2026-11157.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://mrxn.net/jswz/easy7-rest-file-uploadFile-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 天地伟业Easy7 uploadLedImage 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dHNQdkoqISOwPTgfBpjbaQ0eJ6Jc761f2Rn3z85neqImDoZLXNJqTby5B7Sv4flbdJAQW1eINxZEtcABiH5YaAojPdIX7wHPpo4X5YTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：天地伟业Easy7
- **收录日期**：2026-04-28
- **PoC 状态**：Not yet public

## 描述

该系统的 uploadLedImage 接口存在前台的任意文件上传接口，攻击者可构造请求包，上传webshell文件并保存在任意路径，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-rest-file-uploadLedImage-rce.html
- https://ddpoc.com/DVB-2026-11157.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://mrxn.net/jswz/easy7-rest-file-uploadFile-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
