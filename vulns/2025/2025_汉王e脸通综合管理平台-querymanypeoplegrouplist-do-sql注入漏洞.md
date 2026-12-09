---
title: 汉王e脸通综合管理平台 queryManyPeopleGroupList.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gSWsO3juiYSYfjSmxIYbNk6lybn2fDchjuEL12YQhGkvC0M1Pvl6SBA19KPgutFaJVihsT2S4eEkXH3UtXdk4eeV8uGcBQWtvnVi7VrolEt9DFWuMg6teZsqR9ao5aYS1VwMczKm
references:
- https://mrxn.net/jswz/hanvon-efacego-queryManyPeopleGroupList-sqli.html
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
- https://cn-sec.com/archives/4229944.html
- https://github.com/kk12-30/2025hvv
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 汉王e脸通综合管理平台 queryManyPeopleGroupList.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gSWsO3juiYSYfjSmxIYbNk6lybn2fDchjuEL12YQhGkvC0M1Pvl6SBA19KPgutFaJVihsT2S4eEkXH3UtXdk4eeV8uGcBQWtvnVi7VrolEt9DFWuMg6teZsqR9ao5aYS1VwMczKm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-06-03
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryManyPeopleGroupList-sqli.html
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
- https://cn-sec.com/archives/4229944.html
- https://github.com/kk12-30/2025hvv
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://github.com/Mr-xn/Penetration_Testing_POC
