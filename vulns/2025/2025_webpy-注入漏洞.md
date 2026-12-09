---
title: webpy 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: webpy
published: '2025-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7A56yCjxKgmpcC8hx6BFD5_Xg35qyuq7aUSYCrzBZFRaFjZF-LzPNvMkBw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-3818
- https://www.knowsafe.com/ti/info/0/995663
- https://vuldb.com/?id.305724
- https://vigilance.fr/vulnerability/webpy-SQL-injection-via-process-insert-query-47292
- https://access.redhat.com/security/cve/cve-2025-3818
- https://security-tracker.debian.org/tracker/CVE-2025-3818
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2025-3818
---

# webpy 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7A56yCjxKgmpcC8hx6BFD5_Xg35qyuq7aUSYCrzBZFRaFjZF-LzPNvMkBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：webpy
- **收录日期**：2025-04-22
- **PoC 状态**：Not yet public

## 描述

webpy是webpy开源的一个简单而强大的python web框架。 webpy 0.70版本存在注入漏洞，该漏洞源于对文件web/db.py中参数seqname的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-3818
- https://www.knowsafe.com/ti/info/0/995663
- https://vuldb.com/?id.305724
- https://vigilance.fr/vulnerability/webpy-SQL-injection-via-process-insert-query-47292
- https://access.redhat.com/security/cve/cve-2025-3818
- https://security-tracker.debian.org/tracker/CVE-2025-3818
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2025-3818
