---
title: HCL AppScan Traffic Recorder 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: HCL AppScan Traffic Recorder
published: '2025-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0ucqpK7O8lmKUV5pQSh6hkhQbTrjVU2LpFJYsVNrU84QCXAnYHOlEWUT2EkwOjnbWXVOXPLEGF0VAZ88L2MaiYPTTmBW_HY2
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-30143
- https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0119824
- https://www.knowsafe.com/ti/info/0/994388
- https://www.nsfocus.net/vulndb/116820
- https://cve.imfht.com/product/HCL%20AppScan%20Traffic%20Recorder
- https://cve.imfht.com/detail/CVE-2024-30143
- https://www.cvedetails.com/cve/CVE-2024-30143/
- https://support.hcl-software.com/community?id=community_blog&sys_id=009ea94d331ce2d0159a05273e5c7bd7
---

# HCL AppScan Traffic Recorder 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0ucqpK7O8lmKUV5pQSh6hkhQbTrjVU2LpFJYsVNrU84QCXAnYHOlEWUT2EkwOjnbWXVOXPLEGF0VAZ88L2MaiYPTTmBW_HY2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：HCL AppScan Traffic Recorder
- **收录日期**：2025-03-20
- **PoC 状态**：Not yet public

## 描述

HCL AppScan Traffic Recorder是印度HCL公司的一个流量记录器。 HCL AppScan Traffic Recorder存在路径遍历漏洞，该漏洞源于未能充分中和文件名中的特殊字符，可能导致完全破坏或接管应用程序或运行应用程序的计算机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-30143
- https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0119824
- https://www.knowsafe.com/ti/info/0/994388
- https://www.nsfocus.net/vulndb/116820
- https://cve.imfht.com/product/HCL%20AppScan%20Traffic%20Recorder
- https://cve.imfht.com/detail/CVE-2024-30143
- https://www.cvedetails.com/cve/CVE-2024-30143/
- https://support.hcl-software.com/community?id=community_blog&sys_id=009ea94d331ce2d0159a05273e5c7bd7
