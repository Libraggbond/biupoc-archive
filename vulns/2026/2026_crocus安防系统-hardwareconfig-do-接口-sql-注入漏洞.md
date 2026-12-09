---
title: Crocus安防系统 /HardwareConfig.do 接口 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: Crocus安防系统
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NKDGw3cFP8dmD7-oHUzIpWMRiuv6G6fJoj54qlw8t1XUwujDSsnQs1u5IKH8k0bq4d5Df1s-9c4SOX67PqkA49WMFjiqIU3stXJhbREPxFob3Y3fJ0ZPmg
references:
- https://www.gm7.org/archives/40728
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# Crocus安防系统 /HardwareConfig.do 接口 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NKDGw3cFP8dmD7-oHUzIpWMRiuv6G6fJoj54qlw8t1XUwujDSsnQs1u5IKH8k0bq4d5Df1s-9c4SOX67PqkA49WMFjiqIU3stXJhbREPxFob3Y3fJ0ZPmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：Crocus安防系统
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

Crocus安防系统的/HardwareConfig.do?Action=ReadTask接口存在SQL时间盲注漏洞，攻击者可通过构造恶意State参数注入SQL语句，利用sleep函数实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/40728
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
