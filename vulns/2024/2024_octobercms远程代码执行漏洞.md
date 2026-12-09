---
title: Octobercms远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: octobercms
product: Octobercms
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PH6kNGcMn8QLQFY_CqRpgLdWyGltgzJZnlLkETxTaphUzxlCSSTRYMENsr5BhL19tp0DeD-C4w3fdtLB9A
references:
- https://github.com/advisories/GHSA-8v7h-cpc2-r8jp
- https://github.com/advisories/GHSA-79jw-2f46-wv22
- https://cyllective.com/blog/posts/cve-2022-21705-octobercms/
- https://cyllective.com/blog/posts/cve-2021-32649-octobercms/
- https://www.exploit-db.com/exploits/41936
- https://github.com/octobercms/october/security/advisories/GHSA-79jw-2f46-wv22
- https://github.com/octobercms/library/commit/c393c5ce9ca2c5acc3ed6c9bb0dab5ffd61965fe
- https://nvd.nist.gov/vuln/detail/CVE-2022-21705
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2021-32649
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-24800
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-35944
- https://avd.aliyun.com/detail?id=AVD-2023-25365
- https://feedly.com/cve/vendors/octobercms
- https://pentest-tools.com/vulnerabilities-exploits/october-cms-remote-code-execution_1584
- https://github.com/octobercms/october/security/advisories/GHSA-x4q7-m6fp-4v9v
---

# Octobercms远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PH6kNGcMn8QLQFY_CqRpgLdWyGltgzJZnlLkETxTaphUzxlCSSTRYMENsr5BhL19tp0DeD-C4w3fdtLB9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Octobercms
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Octobercms存在远程代码执行漏洞，此漏洞是对用户输入校验不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-8v7h-cpc2-r8jp
- https://github.com/advisories/GHSA-79jw-2f46-wv22
- https://cyllective.com/blog/posts/cve-2022-21705-octobercms/
- https://cyllective.com/blog/posts/cve-2021-32649-octobercms/
- https://www.exploit-db.com/exploits/41936
- https://github.com/octobercms/october/security/advisories/GHSA-79jw-2f46-wv22
- https://github.com/octobercms/library/commit/c393c5ce9ca2c5acc3ed6c9bb0dab5ffd61965fe
- https://nvd.nist.gov/vuln/detail/CVE-2022-21705
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2021-32649
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-24800
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-35944
- https://avd.aliyun.com/detail?id=AVD-2023-25365
- https://feedly.com/cve/vendors/octobercms
- https://pentest-tools.com/vulnerabilities-exploits/october-cms-remote-code-execution_1584
- https://github.com/octobercms/october/security/advisories/GHSA-x4q7-m6fp-4v9v
