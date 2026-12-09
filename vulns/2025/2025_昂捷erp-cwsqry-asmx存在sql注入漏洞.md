---
title: 昂捷ERP cwsqry.asmx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 昂捷ERP
published: '2025-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gL8wYFmdsLkPWtPMgbjL2Gm9bBhXX0pe9gQ-PjH9dU2uT990yHhjURU26egdA9FrkPCpqVSNM5IDBfJoGf_uHq4akCO8
references:
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://ddpoc.com/DVB-2025-9123.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/record/202502
- https://www.ddpoc.com/DVB-2023-5544.html
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://cn-sec.com/archives/2235279.html
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
---

# 昂捷ERP cwsqry.asmx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gL8wYFmdsLkPWtPMgbjL2Gm9bBhXX0pe9gQ-PjH9dU2uT990yHhjURU26egdA9FrkPCpqVSNM5IDBfJoGf_uHq4akCO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：昂捷ERP
- **收录日期**：2025-04-29
- **PoC 状态**：Not yet public

## 描述

昂捷CRM的cwsqry.asmx接口存在SQL注入漏洞，未经身份验证的攻击者可以利用该漏洞泄露系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://ddpoc.com/DVB-2025-9123.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://mrxn.net/record/202502
- https://www.ddpoc.com/DVB-2023-5544.html
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://cn-sec.com/archives/2235279.html
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
