---
title: 东胜物流 /MvcShipping/MsBaseInfo/GetBANKList SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 东胜
product: 东胜物流
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lBKdI2wP1JIt7zi-FqlSAPYlpNAtOTlYQuV1v0hEKwxqJLq5EKlI5xoh6oqvKBZWoqGoja7iTm3aBtee-Lb75vTiJia9gUsTJa1YzrihLzjTE460pc7AEXA1Dsc
references:
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4229983.html
- https://cn-sec.com/archives/4230118.html
- https://www.gm7.org/archives/4453
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://cn-sec.com/archives/4294684.html
---

# 东胜物流 /MvcShipping/MsBaseInfo/GetBANKList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lBKdI2wP1JIt7zi-FqlSAPYlpNAtOTlYQuV1v0hEKwxqJLq5EKlI5xoh6oqvKBZWoqGoja7iTm3aBtee-Lb75vTiJia9gUsTJa1YzrihLzjTE460pc7AEXA1Dsc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款用于物流管理的综合系统，提供了订单管理、运输调度等功能。该系统的 /GetBANKList 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4229983.html
- https://cn-sec.com/archives/4230118.html
- https://www.gm7.org/archives/4453
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.gm7.org/archives/32778
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://cn-sec.com/archives/4294684.html
