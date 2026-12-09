---
title: MobileIron <= v10.6 LogService 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: ''
product: MobileIron
published: '2020-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MS-r9NYjLEhvrQKIiGz7ehWd8DGs3co_R-A3KvnWmywgxD3zuycPT9qBxnoAEIjwgledzvF5UxWtl_x_j-R4TAu1gUBi5HVBlhnHDhxF-UO4yQ
references:
- https://stack.chaitin.com/vuldb/detail/fd7bee84-0d14-4166-994c-cb9f20a20738
- https://avd.aliyun.com/detail?id=AVD-2020-15505
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-21924
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/MobileIron/%EF%BC%88CVE-2020-15505%EF%BC%89MobileIron%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.acunetix.com/vulnerabilities/web/mobileiron-remote-code-execution-via-logservice/
- https://www.ivanti.com/blog/mobileiron-security-updates-available
- https://www.sentinelone.com/vulnerability-database/cve-2020-15505/
- https://www.connectwise.com/blog/cve-spotlight-mobileiron-rce-cve-2020-15505
- https://www.ncsc.gov.uk/news/alert-multiple-actors-attempt-exploit-mobileiron-vulnerability
---

# MobileIron <= v10.6 LogService 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MS-r9NYjLEhvrQKIiGz7ehWd8DGs3co_R-A3KvnWmywgxD3zuycPT9qBxnoAEIjwgledzvF5UxWtl_x_j-R4TAu1gUBi5HVBlhnHDhxF-UO4yQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：MobileIron
- **收录日期**：2020-07-07
- **PoC 状态**：Not yet public

## 描述

MobileIron Sentry和MobileIron Core都是美国思可信（MobileIron）公司的产品。Sentry是一款智能网关产品。MobileIron Core是一款MobileIron平台的管理控制台组件。该产品支持为设备、应用程序和内容定义安全和管理策略。 MobileIron Core 10.6及之前版本、Connector 10.6及之前版本和Sentry 9.8及之前版本中存在安全漏洞。远程攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/fd7bee84-0d14-4166-994c-cb9f20a20738
- https://avd.aliyun.com/detail?id=AVD-2020-15505
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-21924
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/MobileIron/%EF%BC%88CVE-2020-15505%EF%BC%89MobileIron%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.acunetix.com/vulnerabilities/web/mobileiron-remote-code-execution-via-logservice/
- https://www.ivanti.com/blog/mobileiron-security-updates-available
- https://www.sentinelone.com/vulnerability-database/cve-2020-15505/
- https://www.connectwise.com/blog/cve-spotlight-mobileiron-rce-cve-2020-15505
- https://www.ncsc.gov.uk/news/alert-multiple-actors-attempt-exploit-mobileiron-vulnerability
