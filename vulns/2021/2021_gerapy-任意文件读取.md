---
title: Gerapy 任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: Gerapy
published: '2021-11-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UucaW372TBSsUpK-OhVAY9XzydOXBCjLew-myb4kMuMQkNoVMmsj8ZGHiS1BR1hrHyk
references:
- https://www.ddpoc.com/DVB-2021-3070.html
---

# Gerapy 任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UucaW372TBSsUpK-OhVAY9XzydOXBCjLew-myb4kMuMQkNoVMmsj8ZGHiS1BR1hrHyk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Gerapy
- **收录日期**：2021-11-30
- **PoC 状态**：Not yet public

## 描述

Gerapy是一款基于Scrapy、Scrapyd、Django和Vue.js的分布式爬虫管理框架.该框架存在默认密码，攻击者通过默认密码进入后台后可以使用/api/project/file/read进行文件读取

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3070.html
