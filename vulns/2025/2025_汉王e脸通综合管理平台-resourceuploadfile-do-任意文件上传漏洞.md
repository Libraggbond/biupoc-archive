---
title: 汉王e脸通综合管理平台 resourceUploadFile.do 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1hpq3Cot5Wpuayakp6TyzIzz7fAIpOJ6QLEywD_TlzjkrVbViWuxMfEQMjyeTpb3V2lIVfkZUjG5E65H-6btzVIrgruQRbDS0xZXwSWLvBCaZicCJ0X2UlPmX-QeYc94uaOR5xtxd4Mp
references:
- https://mrxn.net/jswz/hanvon-efacego-dgmCommand-resourceUploadFile-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4450958.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1916800796299411457
---

# 汉王e脸通综合管理平台 resourceUploadFile.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1hpq3Cot5Wpuayakp6TyzIzz7fAIpOJ6QLEywD_TlzjkrVbViWuxMfEQMjyeTpb3V2lIVfkZUjG5E65H-6btzVIrgruQRbDS0xZXwSWLvBCaZicCJ0X2UlPmX-QeYc94uaOR5xtxd4Mp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-06-03
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-dgmCommand-resourceUploadFile-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4450958.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1916800796299411457
