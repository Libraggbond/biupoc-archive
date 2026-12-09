---
title: 汉王e脸通综合管理平台 getValidEmpForGroup SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2xBChu4yxL2QxGJEpYey6u7L24gB9CK2t1m3EVRU_wa3Tw05fQk8g7W7Q0g6n64luyd66vk1N5LKI5TNkcuY6BOjb8CgjtwfK6AOZARigjwQiabNDkD6lWFnCFseB_w
references:
- https://mrxn.net/jswz/hanvon-efacego-getValidEmpForGroup-sqli.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://blog.csdn.net/murphysec/article/details/149058449
---

# 汉王e脸通综合管理平台 getValidEmpForGroup SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2xBChu4yxL2QxGJEpYey6u7L24gB9CK2t1m3EVRU_wa3Tw05fQk8g7W7Q0g6n64luyd66vk1N5LKI5TNkcuY6BOjb8CgjtwfK6AOZARigjwQiabNDkD6lWFnCFseB_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台 getValidEmpForGroup 接口存在 SQL 注入漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-getValidEmpForGroup-sqli.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://blog.csdn.net/murphysec/article/details/149058449
