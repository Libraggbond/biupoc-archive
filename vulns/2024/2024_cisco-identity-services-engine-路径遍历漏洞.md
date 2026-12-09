---
title: Cisco Identity Services Engine 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: cisco
product: Gin
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SuTbC2Kr4jsT479iCuGydj9zIycnJtg-bKA8EgJw59HAy8Nfjng9j7SQo0uFoQJSHXoZjmt53nWDyt8aRt8n7jhG_OsvfOqGarA
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-traversal-8bYndVrZ
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-ise-rce-traversal-8bYndVrZ.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-20148/
- https://community.cisco.com/t5/security-knowledge-base/cisco-ise-related-vulnerability-cve-2026-20147-amp-20148/ta-p/5546441
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-traversal-ZTUgMYhu
- https://bst.cisco.com/quickview/bug/CSCws52717
- https://www.tenable.com/plugins/nessus/306557
- https://www.rapid7.com/db/vulnerabilities/cisco-ise-cve-2026-20148/
---

# Cisco Identity Services Engine 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SuTbC2Kr4jsT479iCuGydj9zIycnJtg-bKA8EgJw59HAy8Nfjng9j7SQo0uFoQJSHXoZjmt53nWDyt8aRt8n7jhG_OsvfOqGarA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Gin
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Identity Services Engine（Cisco ISE）是美国思科（Cisco）公司的一款环境感知平台（ISE身份服务引擎）。该平台通过收集网络、用户和设备中的实时信息，制定并实施相应策略来监管网络。 Cisco Identity Services Engine存在路径遍历漏洞，该漏洞源于API请求中对用户提供的参数验证不足。远程攻击者对基于Web的管理界面的用户发起跨站脚本(XSS)攻击、执行路径遍历攻击、读取和删除受影响设备上的任意文件，或通过设备发起服务器端请求伪造(SSRF)攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-rce-traversal-8bYndVrZ
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-ise-rce-traversal-8bYndVrZ.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-20148/
- https://community.cisco.com/t5/security-knowledge-base/cisco-ise-related-vulnerability-cve-2026-20147-amp-20148/ta-p/5546441
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-traversal-ZTUgMYhu
- https://bst.cisco.com/quickview/bug/CSCws52717
- https://www.tenable.com/plugins/nessus/306557
- https://www.rapid7.com/db/vulnerabilities/cisco-ise-cve-2026-20148/
