---
title: Orangehrm 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: OrangeHRM
published: '2022-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s43qsdrt5Z0xds98SL8zOf9I0ruS8N61QoEloefKYDZLJOqINpBFwDRazWqUvRrIN0Jw83m0oA
references:
- https://avd.aliyun.com/detail?id=AVD-2022-28985
- https://cve.imfht.com/detail/CVE-2011-5258
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-36322
- https://nvd.nist.gov/vuln/detail/CVE-2022-28985
- https://app.opencve.io/cve/?vendor=orangehrm
- https://github.com/orangehrm/orangehrm/issues/1217
- https://github.com/advisories/GHSA-rhjq-68v2-wq5j
- https://cve.imfht.com/detail/CVE-2014-100021
- https://www.immuniweb.com/advisory/HTB23057
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75473
---

# Orangehrm 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s43qsdrt5Z0xds98SL8zOf9I0ruS8N61QoEloefKYDZLJOqINpBFwDRazWqUvRrIN0Jw83m0oA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：OrangeHRM
- **收录日期**：2022-04-13
- **PoC 状态**：Not yet public

## 描述

Orangehrm是美国Orangehrm公司的一套人力资源管理系统（HRM）。该系统支持人事信息管理、休假管理、考勤管理和招聘管理等功能。 Orangehrm 4.10 版本存在跨站脚本漏洞，该漏洞源于 createVideo[linkAddress] 存在存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-28985
- https://cve.imfht.com/detail/CVE-2011-5258
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-36322
- https://nvd.nist.gov/vuln/detail/CVE-2022-28985
- https://app.opencve.io/cve/?vendor=orangehrm
- https://github.com/orangehrm/orangehrm/issues/1217
- https://github.com/advisories/GHSA-rhjq-68v2-wq5j
- https://cve.imfht.com/detail/CVE-2014-100021
- https://www.immuniweb.com/advisory/HTB23057
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75473
