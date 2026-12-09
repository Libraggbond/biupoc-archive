---
title: 索贝 /sobey-mchEditor/watermark/upload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,HW-2025
vendor: 索贝
product: 索贝
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bM28fylCVJfZqy-wkH76ko92ZCNzTkFw6UBdEAQAzO5x5nvYDronXx0K-FRVxjKyM8DTzPtPgwcTud6BzdSeAXiAc5qd8AeL0xR9ZjJnpBlDd8lUJQc
references:
- https://mrxn.net/jswz/sobey-watermark-upload-rce.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-14182
- https://www.cve.org/CVERecord?id=CVE-2025-14182
- https://vuldb.com/?id.334602
- https://avd.aliyun.com/detail?id=AVD-2025-14182
- https://cn-sec.com/archives/4360629.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-14182/
- https://github.com/advisories/GHSA-gphh-v52r-j3fw
- https://www.knowsafe.com/ti/info/0/1003441
---

# 索贝 /sobey-mchEditor/watermark/upload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bM28fylCVJfZqy-wkH76ko92ZCNzTkFw6UBdEAQAzO5x5nvYDronXx0K-FRVxjKyM8DTzPtPgwcTud6BzdSeAXiAc5qd8AeL0xR9ZjJnpBlDd8lUJQc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,HW-2025
- **影响产品**：索贝
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

索贝产品的文件上传功能存在安全漏洞，攻击者可以通过上传特制的文件（如JSP文件），在服务器上执行恶意代码，可能导致服务器被完全控制，敏感数据泄露或篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-watermark-upload-rce.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-14182
- https://www.cve.org/CVERecord?id=CVE-2025-14182
- https://vuldb.com/?id.334602
- https://avd.aliyun.com/detail?id=AVD-2025-14182
- https://cn-sec.com/archives/4360629.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-14182/
- https://github.com/advisories/GHSA-gphh-v52r-j3fw
- https://www.knowsafe.com/ti/info/0/1003441
