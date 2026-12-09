---
title: Hewlett Packard Enterprise AOS 操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Hewlett Packard Enterprise AOS
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8CQgvBExEpUiya3UIAePeTZQR-Tql6XiYR5RaZsZ7KFbhlU33rKxcelOlbJ7IaPmG4TWTUcVOhCgHR97b8ZbEdH-lm0DFFUQDBdYgtMCDMCW1PlZ46Kb9g
references:
- https://cve.imfht.com/detail/CVE-2025-27078
- https://cve.imfht.com/detail/CVE-2025-27079
- https://www.nsfocus.net/vulndb/121288
- https://cve.scap.org.cn/vulnerability/VHN-349920
- https://www.nsfocus.net/vulndb/121293
- https://avd.aliyun.com/product?prod=arubaos&page=0
- https://vulners.com/cve/CVE-2025-27078
- https://www.nsfocus.net/vulndb/121311
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw04957en_us&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05048en_us&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05049en_us&docLocale=en_US
- https://securityaffairs.com/189278/security/hewlett-packard-enterprise-fixes-critical-authentication-bypass-in-aruba-aos-cx.html
---

# Hewlett Packard Enterprise AOS 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8CQgvBExEpUiya3UIAePeTZQR-Tql6XiYR5RaZsZ7KFbhlU33rKxcelOlbJ7IaPmG4TWTUcVOhCgHR97b8ZbEdH-lm0DFFUQDBdYgtMCDMCW1PlZ46Kb9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Hewlett Packard Enterprise AOS
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Hewlett Packard Enterprise AOS（HPE AOS）是美国慧与（Hewlett Packard Enterprise）公司的一款用于数据中心、园区和边缘的网络操作系统。 Hewlett Packard Enterprise AOS存在操作系统命令注入漏洞，该漏洞源于系统二进制文件存在漏洞，允许认证远程攻击者通过CLI注入命令到底层操作系统，可能导致系统完全被接管。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-27078
- https://cve.imfht.com/detail/CVE-2025-27079
- https://www.nsfocus.net/vulndb/121288
- https://cve.scap.org.cn/vulnerability/VHN-349920
- https://www.nsfocus.net/vulndb/121293
- https://avd.aliyun.com/product?prod=arubaos&page=0
- https://vulners.com/cve/CVE-2025-27078
- https://www.nsfocus.net/vulndb/121311
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw04957en_us&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05048en_us&docLocale=en_US
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbnw05049en_us&docLocale=en_US
- https://securityaffairs.com/189278/security/hewlett-packard-enterprise-fixes-critical-authentication-bypass-in-aruba-aos-cx.html
