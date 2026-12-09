---
title: 汉王e脸通综合管理平台 querySysAuthStr.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_8dRHoO6Leygl2zO9sA6SnWH-7xfu25G7-DS0d-qHKPGcqX0ThZy2rcNDz4QYqGrQPMQXQ2gu9tH-RHhtbdIAcguqmLTtWpKK237bC1EcW0di5zpk-axQLmXf00B
references:
- https://mrxn.net/jswz/hanvon-efacego-querySysAuthStr-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-Check-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://www.ddpoc.com/DVB-2025-9263.html
---

# 汉王e脸通综合管理平台 querySysAuthStr.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_8dRHoO6Leygl2zO9sA6SnWH-7xfu25G7-DS0d-qHKPGcqX0ThZy2rcNDz4QYqGrQPMQXQ2gu9tH-RHhtbdIAcguqmLTtWpKK237bC1EcW0di5zpk-axQLmXf00B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-08-15
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是汉王公司研发的一款基于生物识别技术的智慧园区管理软件，集成了考勤管理、门禁管理、访客管理、巡更管理、消费管理、车控管理、梯控管理、人事管理等多个模块，广泛应用于政府、企业、监狱、学校、智慧社区等多个领域，实现无接触式快速通行，提升管理效率和安全性。其管理平台的querySysAuthStr.do 接口存在 SQL注入漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露、数据篡改甚至系统权限提升，影响系统数据安全和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-querySysAuthStr-sqli.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B1%89%E7%8E%8B%E4%BA%BA%E8%84%B8%E8%80%83%E5%8B%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-Check-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1917125480136097794
- https://www.ddpoc.com/DVB-2025-9263.html
