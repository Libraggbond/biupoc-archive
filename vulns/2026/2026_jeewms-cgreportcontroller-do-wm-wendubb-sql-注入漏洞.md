---
title: JeeWMS cgReportController.do wm_wendubb SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_2A1ryRy5n8a00xrOz4Ud8ICklDPQVJS5h0bnD2wiDitbRFvoJ38Cyyj9Ocbon55XO0jvBM2L6i-z-Qva4HmuNyE6WOqorRdhJd1L7DfrcZL
references:
- https://gobysec.net/updates#
---

# JeeWMS cgReportController.do wm_wendubb SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_2A1ryRy5n8a00xrOz4Ud8ICklDPQVJS5h0bnD2wiDitbRFvoJ38Cyyj9Ocbon55XO0jvBM2L6i-z-Qva4HmuNyE6WOqorRdhJd1L7DfrcZL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

JEEWMS（Java企业级仓储管理系统）是一款基于Java开发的企业级仓储管理系统，专注于仓储物流管理、库存控制、供应链协同等功能，广泛应用于制造、零售、电商等行业的仓储管理场景。JEEWMS cgReportController.do 接口的 wendu_cjsj_end 参数存在SQL注入漏洞，攻击者可利用报错注入获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
