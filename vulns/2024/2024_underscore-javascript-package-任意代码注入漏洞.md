---
title: Underscore JavaScript Package 任意代码注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: Underscore
published: '2024-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Uf7C77ZQw6ZDz3XJM0Ji3fo5ftrqMt5O6sAA_ZR70ZhQ7aosM5XoC34z-WjDuONfh1q0tTOt4FAdqMUWXlEa4X2ZJavM_DKBrd7Bs5g9Ztd
references:
- https://nvd.nist.gov/vuln/detail/cve-2021-23358
- https://github.com/advisories/GHSA-cf4h-3jhx-xvhq
- https://security.snyk.io/vuln/SNYK-JS-UNDERSCORE-1080984
- https://www.sentinelone.com/vulnerability-database/cve-2021-23358/
- https://www.acunetix.com/vulnerabilities/web/underscore-js-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2021-23358/
- https://www.tenable.com/plugins/was/112982
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2021-23358
- https://jira.atlassian.com/browse/CONFSERVER-74276
- https://www.tenablecloud.cn/plugins/was/112982
- https://cve.imfht.com/detail/CVE-2021-23358
---

# Underscore JavaScript Package 任意代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Uf7C77ZQw6ZDz3XJM0Ji3fo5ftrqMt5O6sAA_ZR70ZhQ7aosM5XoC34z-WjDuONfh1q0tTOt4FAdqMUWXlEa4X2ZJavM_DKBrd7Bs5g9Ztd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：Underscore
- **收录日期**：2024-07-04
- **PoC 状态**：Not yet public

## 描述

Underscore JavaScript Package 存在任意代码注入漏洞。该漏洞是由于未对变量参数做有效的校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2021-23358
- https://github.com/advisories/GHSA-cf4h-3jhx-xvhq
- https://security.snyk.io/vuln/SNYK-JS-UNDERSCORE-1080984
- https://www.sentinelone.com/vulnerability-database/cve-2021-23358/
- https://www.acunetix.com/vulnerabilities/web/underscore-js-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2021-23358/
- https://www.tenable.com/plugins/was/112982
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2021-23358
- https://jira.atlassian.com/browse/CONFSERVER-74276
- https://www.tenablecloud.cn/plugins/was/112982
- https://cve.imfht.com/detail/CVE-2021-23358
