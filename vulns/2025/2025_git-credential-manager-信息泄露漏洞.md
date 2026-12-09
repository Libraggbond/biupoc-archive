---
title: Git Credential Manager 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: Git Credential Manager
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YiSGVIsDZSNkzgY_dcIEXjrRf2aVB3-uMbK55rBHpBEt5jUzLrc8K0B0nIUBebeoS2lwiO4lf382sBK4VmpfK-LjSxg
references:
- https://nvd.nist.gov/vuln/detail/cve-2024-50338
- https://github.com/git-ecosystem/git-credential-manager/security/advisories/GHSA-86c2-4x57-wc8g
- https://www.sentinelone.com/vulnerability-database/cve-2024-50338/
- https://support.huaweicloud.com/bestpractice-hss2.0/hss_06_0026.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-52006
- https://avd.aliyun.com/detail?id=AVD-2024-52006
- https://juejin.cn/post/6962745207251009572
- https://www.nsfocus.com.cn/html/2020/39_0416/899.html
- https://github.com/git-ecosystem/git-credential-manager/security
- https://cn-sec.com/archives/3681941.html
---

# Git Credential Manager 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YiSGVIsDZSNkzgY_dcIEXjrRf2aVB3-uMbK55rBHpBEt5jUzLrc8K0B0nIUBebeoS2lwiO4lf382sBK4VmpfK-LjSxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Git Credential Manager
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Git Credential Manager（GCM）是Git Ecosystem开源的一个安全的 Git 凭据助手。 Git Credential Manager存在信息泄露漏洞。攻击者利用该漏洞可以捕获另一个 Git 远程的凭证。以下产品和版本受到影响：Microsoft Visual Studio 2017 version 15.9 (includes 15.0 - 15.8),Microsoft Visual Studio 2019 version 16.11 (includes 16.0 - 16.10),Microsoft Visual Studio 2022 version 17.6,Microsoft Visual Studio 2022 version 17.8,Microsoft Visual Studio 2022 version 17.10,Microsoft Visual Studio 2022 version 17.12。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2024-50338
- https://github.com/git-ecosystem/git-credential-manager/security/advisories/GHSA-86c2-4x57-wc8g
- https://www.sentinelone.com/vulnerability-database/cve-2024-50338/
- https://support.huaweicloud.com/bestpractice-hss2.0/hss_06_0026.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-52006
- https://avd.aliyun.com/detail?id=AVD-2024-52006
- https://juejin.cn/post/6962745207251009572
- https://www.nsfocus.com.cn/html/2020/39_0416/899.html
- https://github.com/git-ecosystem/git-credential-manager/security
- https://cn-sec.com/archives/3681941.html
