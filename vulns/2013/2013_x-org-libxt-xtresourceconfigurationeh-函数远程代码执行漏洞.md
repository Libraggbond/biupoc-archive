---
title: X.Org libXt ‘_XtResourceConfigurationEH()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXt
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xv3Me3_tIep9f0bLi1lFcXYf445C1XLXvQCB7XEhfqfEV111aoAZ5sGaSQ6_yku6WUd8Fh1YD2nmWlJeVUwi-z0upampw9tGM5tRD05LlQsEjZkihx24fV214vSEhdhu9ATSsQgELQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2002
- https://access.redhat.com/security/cve/cve-2013-2002
- http://202.112.51.190:8080/vulns/2?related=VHN-62003
- https://primitivism29.rssing.com/chan-15546757/article50.html
- https://devhub.checkmarx.com/cve-details/cve-2013-2002/
- https://github.com/advisories/GHSA-c9x5-r9w6-9jg6
- https://www.tenable.com/plugins/nessus/218048
- https://lists.suse.com/pipermail/sle-security-updates/2014-July/000914.html
- https://ubuntu.com/security/cves?package=libxt
---

# X.Org libXt ‘_XtResourceConfigurationEH()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xv3Me3_tIep9f0bLi1lFcXYf445C1XLXvQCB7XEhfqfEV111aoAZ5sGaSQ6_yku6WUd8Fh1YD2nmWlJeVUwi-z0upampw9tGM5tRD05LlQsEjZkihx24fV214vSEhdhu9ATSsQgELQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXt
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXt是X.Org基金会运作的一个X工具集内置库。 X.org libXt 1.1.3以及更早版本中存在缓冲区溢出漏洞。具有X servers权限的攻击者可通过向_XtResourceConfigurationEH函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2002
- https://access.redhat.com/security/cve/cve-2013-2002
- http://202.112.51.190:8080/vulns/2?related=VHN-62003
- https://primitivism29.rssing.com/chan-15546757/article50.html
- https://devhub.checkmarx.com/cve-details/cve-2013-2002/
- https://github.com/advisories/GHSA-c9x5-r9w6-9jg6
- https://www.tenable.com/plugins/nessus/218048
- https://lists.suse.com/pipermail/sle-security-updates/2014-July/000914.html
- https://ubuntu.com/security/cves?package=libxt
