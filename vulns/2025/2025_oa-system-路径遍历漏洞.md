---
title: oa_system 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: oa_system
published: '2025-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lQWBeh4pq8Gy7qxBIg7rSrIQGYVFcxJdwtaYQrfd2_Plc8OPMhRBQ-Oa16fVcdlwioJESko
references:
- https://www.knowsafe.com/ti/info/0/997048
- https://www.knowsafe.com/ti/info/0/997030
- https://nvd.nist.gov/vuln/detail/CVE-2025-5544
- https://nvd.nist.gov/vuln/detail/CVE-2025-5545
- https://github.com/honorseclab/vulns/blob/main/aaluoxiang_oasystem/ArbitaryFileRead01.md
- https://github.com/honorseclab/vulns/blob/main/aaluoxiang_oasystem/ArbitaryFileRead02.md
- https://www.cvedetails.com/cve/CVE-2025-5544/
- https://github.com/advisories/GHSA-mpvw-rmrv-gjvw
---

# oa_system 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lQWBeh4pq8Gy7qxBIg7rSrIQGYVFcxJdwtaYQrfd2_Plc8OPMhRBQ-Oa16fVcdlwioJESko) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：oa_system
- **收录日期**：2025-06-07
- **PoC 状态**：Not yet public

## 描述

oa_system是aaluoxiang个人开发者的一个面向组织的日常运作和管理，员工及管理者使用的应用系统。 aaluoxiang oa_system存在路径遍历漏洞，该漏洞源于对文件src/main/java/cn/gson/oasys/controller/user/UserpanelController.java的错误操作导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/997048
- https://www.knowsafe.com/ti/info/0/997030
- https://nvd.nist.gov/vuln/detail/CVE-2025-5544
- https://nvd.nist.gov/vuln/detail/CVE-2025-5545
- https://github.com/honorseclab/vulns/blob/main/aaluoxiang_oasystem/ArbitaryFileRead01.md
- https://github.com/honorseclab/vulns/blob/main/aaluoxiang_oasystem/ArbitaryFileRead02.md
- https://www.cvedetails.com/cve/CVE-2025-5544/
- https://github.com/advisories/GHSA-mpvw-rmrv-gjvw
