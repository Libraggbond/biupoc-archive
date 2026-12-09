---
title: 汉王e脸通综合管理平台 meetingFileManage.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-03 11:12:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l5G_COscoepJSsPKPNMQuLvWH5Tl1vCWVakUfGdomwKFrtXXw4bnsbWSELrtH2T1LZTra7ZZZngWC-Xym7oiBognHCqmroiVhbj14jex17BfokcJi9gcuS17M8l94MI
references:
- https://blog.csdn.net/murphysec/article/details/149058449
- https://mrxn.net/jswz/hanvon-efacego-meetingFileManage-sqli.html
- https://www.wlaqsys.com/archives/11708
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/10
- https://mrxn.net/jswz/page/15
---

# 汉王e脸通综合管理平台 meetingFileManage.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l5G_COscoepJSsPKPNMQuLvWH5Tl1vCWVakUfGdomwKFrtXXw4bnsbWSELrtH2T1LZTra7ZZZngWC-Xym7oiBognHCqmroiVhbj14jex17BfokcJi9gcuS17M8l94MI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-03 11:12:00
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台 meetingFileManage.do 接口存在SQL注入漏洞，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/murphysec/article/details/149058449
- https://mrxn.net/jswz/hanvon-efacego-meetingFileManage-sqli.html
- https://www.wlaqsys.com/archives/11708
- https://zhi.oscs1024.com/category/%E6%BC%8F%E6%B4%9E/page/10
- https://mrxn.net/jswz/page/15
