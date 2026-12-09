---
title: Apache Zeppelin 权限绕过漏洞
cve: ''
severity: 中危
type: 鉴权绕过
vendor: apache
product: Apache Zeppelin
published: '2024-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g9aaKrQsK6tbjARD-udErI8mrQJh727fl12MzxtP7Hfwe6l6YBKqDlxNgk7wM7bZcrh_9WZ-SM3G8F1tTw
references:
- https://avd.aliyun.com/detail?id=AVD-2024-31863
- https://github.com/advisories/GHSA-m65c-wmw9-vmpp
- https://nvd.nist.gov/vuln/detail/CVE-2024-31863
- https://www.openwall.com/lists/oss-security/2024/04/09/6
- https://www.cvedetails.com/cve/CVE-2024-31863/
- https://www.miggo.io/vulnerability-database/cve/CVE-2024-31863
- https://s.apache.org/tx1s1
- https://github.com/hktalent/MyDocs/blob/main/Apache%20Zeppelin%20%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-17936
---

# Apache Zeppelin 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g9aaKrQsK6tbjARD-udErI8mrQJh727fl12MzxtP7Hfwe6l6YBKqDlxNgk7wM7bZcrh_9WZ-SM3G8F1tTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：Apache Zeppelin
- **收录日期**：2024-04-10
- **PoC 状态**：Not yet public

## 描述

Apache Zeppelin是美国阿帕奇（Apache）基金会的一款基于Web的开源笔记本应用程序。该程序支持交互式数据分析和协作文档。 Apache Zeppelin 0.10.1 到 0.11.0版本存在安全漏洞，该漏洞源于通过替换 Apache Zeppelin 中的现有注释，可以绕过身份验证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-31863
- https://github.com/advisories/GHSA-m65c-wmw9-vmpp
- https://nvd.nist.gov/vuln/detail/CVE-2024-31863
- https://www.openwall.com/lists/oss-security/2024/04/09/6
- https://www.cvedetails.com/cve/CVE-2024-31863/
- https://www.miggo.io/vulnerability-database/cve/CVE-2024-31863
- https://s.apache.org/tx1s1
- https://github.com/hktalent/MyDocs/blob/main/Apache%20Zeppelin%20%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-17936
