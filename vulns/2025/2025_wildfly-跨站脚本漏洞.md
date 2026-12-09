---
title: Wildfly 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: WildFly
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xrxGih-9i9XL6w5Z4DZH5UBwoyZKPBRA89LGkDcRLQc5zLwswlt1i7TNgzu_EBYmN-SbnXQ
references:
- https://avd.aliyun.com/detail?id=AVD-2025-23366
- https://security.snyk.io/vuln/SNYK-JAVA-ORGWILDFLYCORE-8302908
- https://github.com/hal/console/security/advisories/GHSA-64gp-r758-8pfm
- https://access.redhat.com/security/cve/cve-2024-10234
- https://cert.kenet.or.ke/cve-2024-10234-wildfly-cross-site-scripting-xss-vulnerability
- https://www.miggo.io/vulnerability-database/cve/CVE-2021-3536
- https://bugzilla.redhat.com/show_bug.cgi?id=2320848
- https://vigilance.fr/vulnerability/Wildfly-Cross-Site-Scripting-dated-22-10-2024-45443
- https://cve.imfht.com/product/WildFly
- https://avd.aliyun.com/product?prod=wildfly
---

# Wildfly 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xrxGih-9i9XL6w5Z4DZH5UBwoyZKPBRA89LGkDcRLQc5zLwswlt1i7TNgzu_EBYmN-SbnXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WildFly
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Wildfly是Wildfly的一款功能强大、模块化且轻量级的应用程序服务器。 Wildfly存在跨站脚本漏洞，该漏洞源于HAL Console组件输入中和不当，导致该输入被输出为网页并提供给其他用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-23366
- https://security.snyk.io/vuln/SNYK-JAVA-ORGWILDFLYCORE-8302908
- https://github.com/hal/console/security/advisories/GHSA-64gp-r758-8pfm
- https://access.redhat.com/security/cve/cve-2024-10234
- https://cert.kenet.or.ke/cve-2024-10234-wildfly-cross-site-scripting-xss-vulnerability
- https://www.miggo.io/vulnerability-database/cve/CVE-2021-3536
- https://bugzilla.redhat.com/show_bug.cgi?id=2320848
- https://vigilance.fr/vulnerability/Wildfly-Cross-Site-Scripting-dated-22-10-2024-45443
- https://cve.imfht.com/product/WildFly
- https://avd.aliyun.com/product?prod=wildfly
