---
title: Johnson Controls CK721-A控制器远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Johnson Controls
published: '2012-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/obOVpqf9N6RRiuTGccqnpFQXOAS1y8YjaVsGbXpb7HeG_hsL8MTWT6Xz50laH4y4wlL-mwmujwPkRRDiIg06p-QnZ6BBXfPTEaA-YfsfiJNVO-oL
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-2607
- https://www.kb.cert.org/vuls/id/MORO-8UYN8P
- https://cve.imfht.com/intel/507571
- https://cve.imfht.com/detail/CVE-2012-2607
- https://www.nsfocus.net/vulndb/20851
- https://avd.aliyun.com/detail?id=AVD-2012-2607
- https://github.com/advisories/GHSA-9mc3-hfj9-6xg7
- https://www.cve.org/CVERecord?id=CVE-2012-2607
- https://security-tracker.debian.org/tracker/CVE-2012-2607
- https://www.threatquarters.com/cves/CVE-2012-2607
---

# Johnson Controls CK721-A控制器远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/obOVpqf9N6RRiuTGccqnpFQXOAS1y8YjaVsGbXpb7HeG_hsL8MTWT6Xz50laH4y4wlL-mwmujwPkRRDiIg06p-QnZ6BBXfPTEaA-YfsfiJNVO-oL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Johnson Controls
- **收录日期**：2012-07-17
- **PoC 状态**：Not yet public

## 描述

Johnson Controls CK721-A控制器固件SSM4388_03.1.0.14_BB之前版本中存在漏洞。远程攻击者可利用该漏洞通过传送到TCP 41014端口（又名下载端口）的特制数据包，执行任意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-2607
- https://www.kb.cert.org/vuls/id/MORO-8UYN8P
- https://cve.imfht.com/intel/507571
- https://cve.imfht.com/detail/CVE-2012-2607
- https://www.nsfocus.net/vulndb/20851
- https://avd.aliyun.com/detail?id=AVD-2012-2607
- https://github.com/advisories/GHSA-9mc3-hfj9-6xg7
- https://www.cve.org/CVERecord?id=CVE-2012-2607
- https://security-tracker.debian.org/tracker/CVE-2012-2607
- https://www.threatquarters.com/cves/CVE-2012-2607
