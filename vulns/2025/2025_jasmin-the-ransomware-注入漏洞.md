---
title: Jasmin The Ransomware 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Jasmin The Ransomware
published: '2025-06-19 00:18:05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/US9VQYKJhNkSVMF9rpCkEDuqmr4CF6oc1r5w6iuzowrM63jZc7RXCQSwT3LQdjledXXirSvCJdI_Xn4
references:
- https://cve.imfht.com/detail/CVE-2025-6096?lang=en
- https://vulners.com/cve/CVE-2025-6096
- https://cve.imfht.com/detail/CVE-2025-10387?lang=en
- https://vuldb.com/ar/vuln/323822
- https://cve.imfht.com/detail/CVE-2025-6095?lang=en
- https://github.com/codesiddhant/jasmin-ransomware
- https://github.com/chebuya/CVE-2024-30851-jasmin-ransomware-path-traversal-poc
- https://www.trendmicro.com/zh_tw/research/24/c/teamcity-vulnerability-exploits-lead-to-jasmin-ransomware.html
- https://sploitus.com/exploit?id=MSF:AUXILIARY-GATHER-JASMIN_RANSOMWARE_SQLI-
- https://cn-sec.com/archives/4900087.html
---

# Jasmin The Ransomware 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/US9VQYKJhNkSVMF9rpCkEDuqmr4CF6oc1r5w6iuzowrM63jZc7RXCQSwT3LQdjledXXirSvCJdI_Xn4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Jasmin The Ransomware
- **收录日期**：2025-06-19 00:18:05
- **PoC 状态**：Not yet public

## 描述

Jasmin The Ransomware是Siddhant Gour个人开发者的一个 ReadTeams 使用的强大的勒索软件安全测试工具。 Jasmin The Ransomware 1.0.1版本存在注入漏洞，该漏洞源于文件/checklogin.php中参数username/password的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-6096?lang=en
- https://vulners.com/cve/CVE-2025-6096
- https://cve.imfht.com/detail/CVE-2025-10387?lang=en
- https://vuldb.com/ar/vuln/323822
- https://cve.imfht.com/detail/CVE-2025-6095?lang=en
- https://github.com/codesiddhant/jasmin-ransomware
- https://github.com/chebuya/CVE-2024-30851-jasmin-ransomware-path-traversal-poc
- https://www.trendmicro.com/zh_tw/research/24/c/teamcity-vulnerability-exploits-lead-to-jasmin-ransomware.html
- https://sploitus.com/exploit?id=MSF:AUXILIARY-GATHER-JASMIN_RANSOMWARE_SQLI-
- https://cn-sec.com/archives/4900087.html
