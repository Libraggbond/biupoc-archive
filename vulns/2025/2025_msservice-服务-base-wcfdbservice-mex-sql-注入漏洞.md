---
title: MSService 服务 /base/WCFDBService/mex SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: MSService服务
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oSgPAEnimvENkFDv018qZ64uVB9dlKMDKxk9Q-ZsJqhP6mkjdWKg0vHim2I73ERDL6wnfLl7XmEbcQCgbIkaKQnWkFw6kMladzQJ7w
references:
- https://github.com/adysec/POC/blob/main/wpoc/MSService/MSService%E6%9C%8D%E5%8A%A1init.do%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# MSService 服务 /base/WCFDBService/mex SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oSgPAEnimvENkFDv018qZ64uVB9dlKMDKxk9Q-ZsJqhP6mkjdWKg0vHim2I73ERDL6wnfLl7XmEbcQCgbIkaKQnWkFw6kMladzQJ7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：MSService服务
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

MSService服务是一款企业级应用服务，该漏洞存在于 /base/WCFDBService/mex 接口中，攻击者可通过构造恶意的SOAP请求，在ExecuteScalar方法的command参数中注入SQL语句，执行任意SQL查询并获取数据库敏感信息，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/MSService/MSService%E6%9C%8D%E5%8A%A1init.do%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
