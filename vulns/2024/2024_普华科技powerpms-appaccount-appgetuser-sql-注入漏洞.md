---
title: 普华科技PowerPMS /APPAccount/APPGetUser SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2023
vendor: ''
product: 普华科技PowerPMS
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rdds09QaD7RNNJG5CaGlHEZcJYXGw1f5efMU4UmW0Mnk29czrKQ0V182z7wXzrsEdB7odO68kLqeLa4NQFJYSUCReDxJIyhCpX_WHgufrsR5Gz8M
references: []
---

# 普华科技PowerPMS /APPAccount/APPGetUser SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rdds09QaD7RNNJG5CaGlHEZcJYXGw1f5efMU4UmW0Mnk29czrKQ0V182z7wXzrsEdB7odO68kLqeLa4NQFJYSUCReDxJIyhCpX_WHgufrsR5Gz8M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2023
- **影响产品**：普华科技PowerPMS
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

PowerPMS 是一款综合性的企业管理系统，它集成了财务管理、销售管理、采购管理、仓储管理以及项目管理等多个功能模块。该系统采用模块化设计，可以根据企业的具体需求进行灵活的配置和二次开发。其接口/APPAccount/APPGetUser?name=1存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
