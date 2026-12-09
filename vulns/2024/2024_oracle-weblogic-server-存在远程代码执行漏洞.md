---
title: Oracle WebLogic Server 存在远程代码执行漏洞
cve: ''
severity: 高危
type: 代码执行
vendor: oracle
product: Oracle
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7g5H5RAsWkqkETqHvt6_FFyyDtyB2JIFn-6zx0blEcl_hIVFOVLeRZM7sYeN7NdngBLyeQMo6U9d9VMCd-VkXuiqJfIPpH_ljYHjtK0W8C4
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11054
---

# Oracle WebLogic Server 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7g5H5RAsWkqkETqHvt6_FFyyDtyB2JIFn-6zx0blEcl_hIVFOVLeRZM7sYeN7NdngBLyeQMo6U9d9VMCd-VkXuiqJfIPpH_ljYHjtK0W8C4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行
- **影响产品**：Oracle
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

Oracle WebLogic Server 存在远程代码执行漏洞，该漏洞是由于当weblogic 开启T3/IIOP协议时，攻击者可以向协议的监听端口发送恶意数据，进而在服务上执行任意代码，导致对关键数据的未授权访问或对所有 Oracle WebLogic Server 可访问数据的完全访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11054
