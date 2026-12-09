---
title: opencms 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: alkacon
product: OpenCms
published: '2025-04-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ueVR022xkOKgQNuJXvYITiQaXWIzuRsKvyqZyZJPiZ50QZWPlAdGCqNsGeUlxk64QxUc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-3317
- https://www.knowsafe.com/ti/info/0/995154
- https://avd.aliyun.com/detail?id=AVD-2025-28099
- https://cert.kenet.or.ke/cve-2025-3317-fumiao-opencms-path-traversal-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2008-1301
- https://advisories.gitlab.com/maven/org.opencms/opencms-core/CVE-2008-1301/
- https://www.cvedetails.com/product/179388/Fumiao-Opencms.html?vendor_id=37371
- https://github.com/advisories/GHSA-xxjj-jhgc-r68f
- https://www.cnvd.org.cn/flaw/flawListByManu/55085
- https://avd.aliyun.com/detail?id=AVD-2019-13237
---

# opencms 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ueVR022xkOKgQNuJXvYITiQaXWIzuRsKvyqZyZJPiZ50QZWPlAdGCqNsGeUlxk64QxUc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：OpenCms
- **收录日期**：2025-04-09
- **PoC 状态**：Not yet public

## 描述

opencms是fumiao个人开发者的一个 CMS 系统。 opencms存在路径遍历漏洞，该漏洞源于对参数path的错误操作会导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-3317
- https://www.knowsafe.com/ti/info/0/995154
- https://avd.aliyun.com/detail?id=AVD-2025-28099
- https://cert.kenet.or.ke/cve-2025-3317-fumiao-opencms-path-traversal-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2008-1301
- https://advisories.gitlab.com/maven/org.opencms/opencms-core/CVE-2008-1301/
- https://www.cvedetails.com/product/179388/Fumiao-Opencms.html?vendor_id=37371
- https://github.com/advisories/GHSA-xxjj-jhgc-r68f
- https://www.cnvd.org.cn/flaw/flawListByManu/55085
- https://avd.aliyun.com/detail?id=AVD-2019-13237
