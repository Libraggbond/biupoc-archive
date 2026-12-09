---
title: 汉王e脸通综合管理平台 getGroupEmployee.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q5hhJTl0x9zMt7IyMSk-RSZRvPZa7B5qFOtqJXPP6YAyt22fWzUNLoJtT9KPAi5j-wbU2gEk7jluXha11wnisyNs0ZXpCblct2kLaQzlFvPEhmyHxmTMyOjSwWpeLA
references:
- https://github.com/kk12-30/2025hvv
- https://mrxn.net/jswz/hanvon-efacego-getGroupEmployee-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/bigblackhat/oFx/blob/main/docs/POCList.md
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 汉王e脸通综合管理平台 getGroupEmployee.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q5hhJTl0x9zMt7IyMSk-RSZRvPZa7B5qFOtqJXPP6YAyt22fWzUNLoJtT9KPAi5j-wbU2gEk7jluXha11wnisyNs0ZXpCblct2kLaQzlFvPEhmyHxmTMyOjSwWpeLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台/getGroupEmployee.do 接口存在 SQL 注入漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://mrxn.net/jswz/hanvon-efacego-getGroupEmployee-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/bigblackhat/oFx/blob/main/docs/POCList.md
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20Check%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
