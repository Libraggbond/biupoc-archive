---
title: Unibox路由器 pms_check.php 存在远程命令执行漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Unibox路由器
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IotS5VWkwKvqFz8a5wfKg7U7hDrXKJCM_YY-1yIawOf7kqil-paUe4Wiwoet0Rm9O0iCaroC6fult-oGTmV36E6XEh7JjdyGvObhlf2TJVK231M_xM83
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-6104
- https://github.com/advisories/GHSA-q46m-9r94-rhrw
- https://www.cvedetails.com/cve/CVE-2025-6104/
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2025/1/Command%20Injection%20Vulnerability%20in%20Wifi-soft%20UniBox%20controller-billing-pms_check.pdf
- https://cert.kenet.or.ke/cve-2025-6104-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://www.ameeba.com/blog/cve-2025-6104-critical-os-command-injection-vulnerability-in-wifi-soft-unibox-controller/
- https://cve.imfht.com/detail/CVE-2025-6104?lang=en
- https://vulners.com/cve/CVE-2025-6104
- https://www.cvelogic.com/cve/CVE-2025-6104
---

# Unibox路由器 pms_check.php 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IotS5VWkwKvqFz8a5wfKg7U7hDrXKJCM_YY-1yIawOf7kqil-paUe4Wiwoet0Rm9O0iCaroC6fult-oGTmV36E6XEh7JjdyGvObhlf2TJVK231M_xM83) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Unibox路由器
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

Unibox路由器 pms_check.php 存在远程命令执行漏洞，由于未对用户输入参数进行充分过滤和验证，攻击者可以通过构造特殊请求注入恶意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-6104
- https://github.com/advisories/GHSA-q46m-9r94-rhrw
- https://www.cvedetails.com/cve/CVE-2025-6104/
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2025/1/Command%20Injection%20Vulnerability%20in%20Wifi-soft%20UniBox%20controller-billing-pms_check.pdf
- https://cert.kenet.or.ke/cve-2025-6104-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://www.ameeba.com/blog/cve-2025-6104-critical-os-command-injection-vulnerability-in-wifi-soft-unibox-controller/
- https://cve.imfht.com/detail/CVE-2025-6104?lang=en
- https://vulners.com/cve/CVE-2025-6104
- https://www.cvelogic.com/cve/CVE-2025-6104
