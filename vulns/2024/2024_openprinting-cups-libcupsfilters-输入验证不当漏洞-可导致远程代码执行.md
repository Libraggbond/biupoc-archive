---
title: OpenPrinting CUPS-libcupsfilters 输入验证不当漏洞 可导致远程代码执行
cve: ''
severity: 高危
type: 其它
vendor: ''
product: OpenPrinting CUPS libcupsfilters
published: '2024-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/71qHos17TBoCj6d3XnmMtGQwl6wZ6-RAjLIUTqNQDZ1lXo1b-ydUi1Dkl-bByfuZl95MZBzNpWse-GKc2J9eGCJ47XMazmGSDcSHQwbo3XfqwsF1DKa-9z9S6iDuMbM3bwR2CswQJzHCuKGKnfzMWQ
references:
- https://www.secrss.com/articles/70723
- https://www.securecodewarrior.com/zh/article/deep-dive-navigating-the-critical-cups-vulnerability-in-gnu-linux-systems
- https://blog.nsfocus.net/unix-cupscve-2024-47076-cve-2024-47175-cve-2024-47176-cve-2024-47177/
- https://www.redhat.com/zh-cn/blog/red-hat-response-openprinting-cups-vulnerabilities
- https://www.anquanke.com/post/id/300521
- https://www.elastic.co/cn/security-labs/cups-overflow
- https://www.gm7.org/archives/91284
- https://www.wiz.io/blog/openprinting-cups-vulnerabilities-cve-2024-47076-cve-2024-47175-cve-2024-47176-cve-2024-47177
- https://www.venustech.com.cn/new_type/aqtg/20240927/27926.html
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alert_Announcements/information_security_information_sharing_1293/
- https://www.sentinelone.com/vulnerability-database/cve-2024-47175/
- https://nsfocusglobal.com/remote-code-execution-vulnerability-alert-of-unix-cups-print-service-cve-2024-47076-cve-2024-47175-cve-2024-47177/
- https://github.com/OpenPrinting/cups-browsed/security/advisories/GHSA-rj88-6mr5-rcw8
---

# OpenPrinting CUPS-libcupsfilters 输入验证不当漏洞 可导致远程代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/71qHos17TBoCj6d3XnmMtGQwl6wZ6-RAjLIUTqNQDZ1lXo1b-ydUi1Dkl-bByfuZl95MZBzNpWse-GKc2J9eGCJ47XMazmGSDcSHQwbo3XfqwsF1DKa-9z9S6iDuMbM3bwR2CswQJzHCuKGKnfzMWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其它
- **影响产品**：OpenPrinting CUPS libcupsfilters
- **收录日期**：2024-09-27
- **PoC 状态**：Not yet public

## 描述

OpenPrinting CUPS-libcupsfilters 输入验证不当漏洞 可导致远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/70723
- https://www.securecodewarrior.com/zh/article/deep-dive-navigating-the-critical-cups-vulnerability-in-gnu-linux-systems
- https://blog.nsfocus.net/unix-cupscve-2024-47076-cve-2024-47175-cve-2024-47176-cve-2024-47177/
- https://www.redhat.com/zh-cn/blog/red-hat-response-openprinting-cups-vulnerabilities
- https://www.anquanke.com/post/id/300521
- https://www.elastic.co/cn/security-labs/cups-overflow
- https://www.gm7.org/archives/91284
- https://www.wiz.io/blog/openprinting-cups-vulnerabilities-cve-2024-47076-cve-2024-47175-cve-2024-47176-cve-2024-47177
- https://www.venustech.com.cn/new_type/aqtg/20240927/27926.html
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alert_Announcements/information_security_information_sharing_1293/
- https://www.sentinelone.com/vulnerability-database/cve-2024-47175/
- https://nsfocusglobal.com/remote-code-execution-vulnerability-alert-of-unix-cups-print-service-cve-2024-47076-cve-2024-47175-cve-2024-47177/
- https://github.com/OpenPrinting/cups-browsed/security/advisories/GHSA-rj88-6mr5-rcw8
