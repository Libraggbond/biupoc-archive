---
title: 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/meeting/meetingFileManage.do SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DzGmBMyNn4bq2ykFFpmGUl7UbKSJBf_bPi1juAmxD_N7ubojf0gVoBpKERj5YppdaTEEBwqd7PR9JWvz1JdOcCGAxMbvdHa8CtXaIFdOFUsyj6-o0FXoPOmwJ24FbjkVv840m3AMDdNz9RFLTTm7yuYmqsDgbIM
references:
- https://blog.csdn.net/murphysec/article/details/149058449
- https://zhi.oscs1024.com/43482.html
- https://mrxn.net/jswz/hanvon-efacego-meetingFileManage-sqli.html
- https://cn-sec.com/archives/4695307.html
- https://nosec.org/m/share/5890.html
- https://www.wlaqsys.com/archives/11708
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
---

# 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/meeting/meetingFileManage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DzGmBMyNn4bq2ykFFpmGUl7UbKSJBf_bPi1juAmxD_N7ubojf0gVoBpKERj5YppdaTEEBwqd7PR9JWvz1JdOcCGAxMbvdHa8CtXaIFdOFUsyj6-o0FXoPOmwJ24FbjkVv840m3AMDdNz9RFLTTm7yuYmqsDgbIM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台存在SQL注入漏洞，攻击者可以通过在/manage/intercom/..;/..;/manage/meeting/meetingFileManage.do接口的参数中注入恶意SQL语句，未经授权地访问或修改数据库中的敏感信息，可能导致数据泄露、篡改或系统崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/murphysec/article/details/149058449
- https://zhi.oscs1024.com/43482.html
- https://mrxn.net/jswz/hanvon-efacego-meetingFileManage-sqli.html
- https://cn-sec.com/archives/4695307.html
- https://nosec.org/m/share/5890.html
- https://www.wlaqsys.com/archives/11708
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
