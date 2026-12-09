---
title: Cisco ISE和Cisco ISE-PIC 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: cisco
product: Cisco ISE
published: '2025-07-19 00:06:02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sG31ywmbvIYnR3JLbOqK06RthUoLouTXYe6SwtdZssI144efspXLXOH0ib-Gadyf0_l15UCV1hd0
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-unauth-rce-ZAd2GnJ6
- https://nvd.nist.gov/vuln/detail/CVE-2025-20281
- https://nvd.nist.gov/vuln/detail/CVE-2025-20337
- https://nvd.nist.gov/vuln/detail/CVE-2025-20282
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-cmd-inj-5WSJcYJB
- https://zeropath.com/blog/cve-2026-20147-cisco-ise-command-injection
- https://community.cisco.com/t5/security-knowledge-base/cisco-ise-related-vulnerability-cve-2026-20136/ta-p/5546416
- https://thehackernews.com/2025/06/critical-rce-flaws-in-cisco-ise-and-ise.html
- https://cve.imfht.com/detail/CVE-2025-20337
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-17188
- https://avd.aliyun.com/detail?id=AVD-2025-20281
---

# Cisco ISE和Cisco ISE-PIC 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sG31ywmbvIYnR3JLbOqK06RthUoLouTXYe6SwtdZssI144efspXLXOH0ib-Gadyf0_l15UCV1hd0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Cisco ISE
- **收录日期**：2025-07-19 00:06:02
- **PoC 状态**：Not yet public

## 描述

Cisco ISE和Cisco ISE-PIC都是美国思科（Cisco）公司的产品。Cisco ISE是一个 NAC 解决方案。用于管理零信任架构中的端点、用户和设备对网络资源的访问。Cisco ISE-PIC是一个组件。 Cisco ISE和Cisco ISE-PIC存在注入漏洞，该漏洞源于用户输入验证不足，可能导致远程攻击者以root权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-unauth-rce-ZAd2GnJ6
- https://nvd.nist.gov/vuln/detail/CVE-2025-20281
- https://nvd.nist.gov/vuln/detail/CVE-2025-20337
- https://nvd.nist.gov/vuln/detail/CVE-2025-20282
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-cmd-inj-5WSJcYJB
- https://zeropath.com/blog/cve-2026-20147-cisco-ise-command-injection
- https://community.cisco.com/t5/security-knowledge-base/cisco-ise-related-vulnerability-cve-2026-20136/ta-p/5546416
- https://thehackernews.com/2025/06/critical-rce-flaws-in-cisco-ise-and-ise.html
- https://cve.imfht.com/detail/CVE-2025-20337
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-17188
- https://avd.aliyun.com/detail?id=AVD-2025-20281
