---
title: 重庆中联信息产业有限责任公司-中联Web服务托管工具接口文档管理 ExecuteQuery 存在SQL注入
cve: ''
severity: 低危
type: SQL注入
vendor: ''
product: 中联Web服务托管工具接口文档管理ExecuteQuery
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4iagflK6oOxytAtIfPFgyoIZQKPq3cfwjNjHnVK9XxUf8LSNPwcdXouQDRx9zXMIrOgJqeUnrXoth-oeqthGnJj5zItqt09bKS6KlQqzpJMxuGRSjggm0ue2-31AlQTevDOCrUDrSwGd6Dt0sygSPMyg5E_ZlEPuerGPXUVJhE6343qQQRR204WQayJTRpFG
references:
- https://www.ddpoc.com/DVB-2025-10381.html
- https://ddpoc.com/DVB-2025-10381.html
- https://ddpoc.com/DVB-2025-10380.html
---

# 重庆中联信息产业有限责任公司-中联Web服务托管工具接口文档管理 ExecuteQuery 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4iagflK6oOxytAtIfPFgyoIZQKPq3cfwjNjHnVK9XxUf8LSNPwcdXouQDRx9zXMIrOgJqeUnrXoth-oeqthGnJj5zItqt09bKS6KlQqzpJMxuGRSjggm0ue2-31AlQTevDOCrUDrSwGd6Dt0sygSPMyg5E_ZlEPuerGPXUVJhE6343qQQRR204WQayJTRpFG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SQL注入
- **影响产品**：中联Web服务托管工具接口文档管理ExecuteQuery
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

该漏洞通过 DBContextSOAP.asmx的ExecuteQuery 接口产生SQL注入，攻击者可获取服务器敏感信息内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10381.html
- https://ddpoc.com/DVB-2025-10381.html
- https://ddpoc.com/DVB-2025-10380.html
