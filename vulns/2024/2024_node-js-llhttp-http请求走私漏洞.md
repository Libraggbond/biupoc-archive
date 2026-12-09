---
title: Node.js llhttp HTTP请求走私漏洞
cve: ''
severity: 高危
type: Other
vendor: ''
product: HTTP
published: '2024-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aqxpLc3PwW4PgRLkXLuoyntcC7K8KAtIZD5dlpFm9o__Y9MXxOd4opS8QKGQ-kLGR7RHLOnmK_bXMQLFPocCRw
references:
- https://www.tenablecloud.cn/plugins/nessus/165634
- https://avd.aliyun.com/detail?id=AVD-2023-30589
- https://github.com/advisories/GHSA-cggh-pq45-6h9x
- https://nvd.nist.gov/vuln/detail/cve-2023-30589
- https://security.snyk.io/vuln/SNYK-UPSTREAM-NODE-5741793
- https://www.sentinelone.com/vulnerability-database/cve-2023-30589/
- https://www.herodevs.com/vulnerability-directory/cve-2023-30589
- https://access.redhat.com/security/cve/CVE-2023-30589
- https://zeropath.com/blog/cve-2022-35256-nodejs-http-request-smuggling
- https://nvd.nist.gov/vuln/detail/cve-2022-35256
- https://nodejs.org/en/blog/vulnerability/september-2022-security-releases
- https://www.sentinelone.com/vulnerability-database/cve-2022-35256/
- https://cloud.tencent.com/developer/article/2562956
- https://hackerone.com/reports/2001873
- https://www.venustech.com.cn/new_type/aqtg/20220713/24167.html
- https://app.opencve.io/cve/?vendor=llhttp
- https://github.com/nodejs/llhttp/security
- https://llhttp.org/
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-32213
- https://nvd.nist.gov/vuln/detail/cve-2025-23167
---

# Node.js llhttp HTTP请求走私漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aqxpLc3PwW4PgRLkXLuoyntcC7K8KAtIZD5dlpFm9o__Y9MXxOd4opS8QKGQ-kLGR7RHLOnmK_bXMQLFPocCRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Other
- **影响产品**：HTTP
- **收录日期**：2024-03-21
- **PoC 状态**：Not yet public

## 描述

Node.js中存在一个HTTP请求走私漏洞，该漏洞是由于传入请求中HTTP头字段的分隔符不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/165634
- https://avd.aliyun.com/detail?id=AVD-2023-30589
- https://github.com/advisories/GHSA-cggh-pq45-6h9x
- https://nvd.nist.gov/vuln/detail/cve-2023-30589
- https://security.snyk.io/vuln/SNYK-UPSTREAM-NODE-5741793
- https://www.sentinelone.com/vulnerability-database/cve-2023-30589/
- https://www.herodevs.com/vulnerability-directory/cve-2023-30589
- https://access.redhat.com/security/cve/CVE-2023-30589
- https://zeropath.com/blog/cve-2022-35256-nodejs-http-request-smuggling
- https://nvd.nist.gov/vuln/detail/cve-2022-35256
- https://nodejs.org/en/blog/vulnerability/september-2022-security-releases
- https://www.sentinelone.com/vulnerability-database/cve-2022-35256/
- https://cloud.tencent.com/developer/article/2562956
- https://hackerone.com/reports/2001873
- https://www.venustech.com.cn/new_type/aqtg/20220713/24167.html
- https://app.opencve.io/cve/?vendor=llhttp
- https://github.com/nodejs/llhttp/security
- https://llhttp.org/
- https://www.miggo.io/vulnerability-database/cve/CVE-2022-32213
- https://nvd.nist.gov/vuln/detail/cve-2025-23167
