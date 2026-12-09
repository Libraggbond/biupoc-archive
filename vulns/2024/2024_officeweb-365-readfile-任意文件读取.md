---
title: OfficeWeb-365-Readfile-任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: microsoft
product: Office Web 365
published: '2024-01-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZmBYIJKUt0d9NG-W2H2tR3SW2xegDiCJ5oDXb8_rGZWoa8QGoTIx0IA_i6MaZmO0e2qgt00wICichFDhPCWoF6Im
references:
- https://www.ddpoc.com/DVB-2024-6042.html
---

# OfficeWeb-365-Readfile-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZmBYIJKUt0d9NG-W2H2tR3SW2xegDiCJ5oDXb8_rGZWoa8QGoTIx0IA_i6MaZmO0e2qgt00wICichFDhPCWoF6Im) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Office Web 365
- **收录日期**：2024-01-29
- **PoC 状态**：Not yet public

## 描述

文件下载或获取文件显示内容页面由于未对传入的文件名进行过滤，利用路径回溯符../跳出程序本身的限制目录，来下载或显示任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6042.html
