---
title: Loggrove 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Loggrove
published: '2025-02-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qoCVSSPvGtyK267M5_uGhH7ADI_qII1L7jOd8OL5kkBNrVYEEQ_iMvEmBx4Aeo5Z4XK_Ow
references:
- https://cve.imfht.com/product/Loggrove
- https://nvd.nist.gov/vuln/detail/CVE-2025-1228
- https://cert.kenet.or.ke/cve-2025-1228-olajowon-loggrove-path-traversal-vulnerability
- https://vuldb.com/vuln/295218
- https://cve.imfht.com/vendor/olajowon
- https://nvd.nist.gov/vuln/detail/CVE-2025-26014
---

# Loggrove 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qoCVSSPvGtyK267M5_uGhH7ADI_qII1L7jOd8OL5kkBNrVYEEQ_iMvEmBx4Aeo5Z4XK_Ow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Loggrove
- **收录日期**：2025-02-15
- **PoC 状态**：Not yet public

## 描述

Loggrove是olajowon个人开发者的一个 Web 平台服务。 Loggrove存在路径遍历漏洞，该漏洞源于Logfile Update Handler组件的/read/?page=1&logfile=LOG_Monitor的path参数包含一个路径遍历漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/product/Loggrove
- https://nvd.nist.gov/vuln/detail/CVE-2025-1228
- https://cert.kenet.or.ke/cve-2025-1228-olajowon-loggrove-path-traversal-vulnerability
- https://vuldb.com/vuln/295218
- https://cve.imfht.com/vendor/olajowon
- https://nvd.nist.gov/vuln/detail/CVE-2025-26014
