---
title: JeeWMS druid 未授权访问漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: jeewms
product: JeeWMS
published: '2025-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u-99wtYkgCaLM5ZTCH41Nluu83O9f8CKg_AH0Lt8pUcxvrU8WgOWY-H4gwFs3j9mE1z9tB-zxOFM4ONA1w
references:
- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://www.ddpoc.com/DVB-2025-9120.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-12347
- https://vuldb.com/?id.287267
- https://github.com/dycccccccc/JEEWMS/blob/main/JEEWMS%20Druid%20monitoring%20interface%20is%20not%20authorized.docx
- https://avd.aliyun.com/detail?id=AVD-2024-12347
- https://cvefeed.io/vuln/detail/CVE-2024-12347
---

# JeeWMS druid 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u-99wtYkgCaLM5ZTCH41Nluu83O9f8CKg_AH0Lt8pUcxvrU8WgOWY-H4gwFs3j9mE1z9tB-zxOFM4ONA1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：JeeWMS
- **收录日期**：2025-04-29
- **PoC 状态**：Not yet public

## 描述

JeeWMS 存在 druid 未授权访问，未授权攻击者可利用此漏洞获取系统如sql语句、url链接、Session等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://www.ddpoc.com/DVB-2025-9120.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-12347
- https://vuldb.com/?id.287267
- https://github.com/dycccccccc/JEEWMS/blob/main/JEEWMS%20Druid%20monitoring%20interface%20is%20not%20authorized.docx
- https://avd.aliyun.com/detail?id=AVD-2024-12347
- https://cvefeed.io/vuln/detail/CVE-2024-12347
