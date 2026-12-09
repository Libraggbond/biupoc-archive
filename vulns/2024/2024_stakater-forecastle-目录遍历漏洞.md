---
title: Stakater Forecastle 目录遍历漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: Stakater Foreastle
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CV1frYIVYT4uNnQW-rsFA0r-qmSAncjsldRvy5rCA3CsoPUkDgbnTotWAJOM8kZ2iyNAkrtbx8k2XtReHDlo
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-40297
- https://github.com/sahar042/CVE-2023-40297
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-40297
- https://advisories.gitlab.com/golang/github.com/stakater/forecastle/CVE-2023-40297/
- https://access.redhat.com/security/cve/cve-2023-40297
- https://security.snyk.io/vuln/SNYK-GOLANG-GITHUBCOMSTAKATERFORECASTLE-6913902
- https://pkg.go.dev/vuln/GO-2024-2865
- https://github.com/advisories/GHSA-x8xm-wrjq-5g54
- https://avd.aliyun.com/detail?id=AVD-2023-40297
- https://www.cve.org/CVERecord?id=CVE-2023-40297
---

# Stakater Forecastle 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CV1frYIVYT4uNnQW-rsFA0r-qmSAncjsldRvy5rCA3CsoPUkDgbnTotWAJOM8kZ2iyNAkrtbx8k2XtReHDlo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：Stakater Foreastle
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

Stakater Forecastle中存在路径遍历漏洞，此漏洞是由于未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-40297
- https://github.com/sahar042/CVE-2023-40297
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-40297
- https://advisories.gitlab.com/golang/github.com/stakater/forecastle/CVE-2023-40297/
- https://access.redhat.com/security/cve/cve-2023-40297
- https://security.snyk.io/vuln/SNYK-GOLANG-GITHUBCOMSTAKATERFORECASTLE-6913902
- https://pkg.go.dev/vuln/GO-2024-2865
- https://github.com/advisories/GHSA-x8xm-wrjq-5g54
- https://avd.aliyun.com/detail?id=AVD-2023-40297
- https://www.cve.org/CVERecord?id=CVE-2023-40297
