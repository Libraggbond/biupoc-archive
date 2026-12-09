---
title: 杭州九麒科技大蚂蚁即时通讯 /Api/Update/down.html 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: ''
product: 杭州九麒科技大蚂蚁即时通讯
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kGPlRMnSB32ihWL4PRPuQRle8e4fkBRWWOPTN4bfXNY0E4yXTFxZ10g0u8fqA28dO3JeGD9ZxJV92YmU91bVoNHlocTD9BPMFKaR4cL6uEFQpyPNRh-ABNXc0eu6jUI2UQTnCWgtV5IXzHY
references:
- https://nosec.org/m/share/5899.html
- https://www.tutusec.com/2650.html
- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.bigant.cn/article/news/435.html
- https://mrxn.net/jswz/bigant-upload_file-rce.html
- https://www.gm7.org/archives/39011
---

# 杭州九麒科技大蚂蚁即时通讯 /Api/Update/down.html 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kGPlRMnSB32ihWL4PRPuQRle8e4fkBRWWOPTN4bfXNY0E4yXTFxZ10g0u8fqA28dO3JeGD9ZxJV92YmU91bVoNHlocTD9BPMFKaR4cL6uEFQpyPNRh-ABNXc0eu6jUI2UQTnCWgtV5IXzHY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：杭州九麒科技大蚂蚁即时通讯
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技 BigAnt-Admin /Api/Update/down.html 接口存在文件读取漏洞，未经身份攻击者可通过该漏洞在服务器端任意文件读取。攻击者可以利用该漏洞读取设备上的任意文件内容，导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5899.html
- https://www.tutusec.com/2650.html
- https://mrxn.net/jswz/bigant-dispersedOrg-upload_file-rce.html
- https://www.bigant.cn/article/news/435.html
- https://mrxn.net/jswz/bigant-upload_file-rce.html
- https://www.gm7.org/archives/39011
