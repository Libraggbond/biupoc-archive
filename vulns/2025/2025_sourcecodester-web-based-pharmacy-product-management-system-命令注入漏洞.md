---
title: SourceCodester Web-based Pharmacy Product Management System 命令注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: SourceCodester Web-based Pharmacy Product Management System
published: '2025-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/83ibqispSxHUytwf8awqz9ZPY7TybxN_jclFwdpOLHfulniMKobrFCz64o5xO2i3QT5Hn0cQKevGqK-IrRPsdrFmn4BayD4I-wLMZ0WOz_XutvSh4_kgBlIcfW8X4tuNrYTVLu8lTw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-3729
- https://cert.kenet.or.ke/cve-2025-3729-sourcecodester-web-based-pharmacy-product-management-system-os-command-injection
- https://github.com/yaklang/IRifyScanResult/blob/main/Web-based%20Pharmacy%20Product%20Management%20System/rce_in_backup.md
- https://vuldb.com/?id.305075
- https://www.knowsafe.com/ti/info/0/995554
- https://www.sourcecodester.com/php/17883/web-based-product-alert-system.html
---

# SourceCodester Web-based Pharmacy Product Management System 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/83ibqispSxHUytwf8awqz9ZPY7TybxN_jclFwdpOLHfulniMKobrFCz64o5xO2i3QT5Hn0cQKevGqK-IrRPsdrFmn4BayD4I-wLMZ0WOz_XutvSh4_kgBlIcfW8X4tuNrYTVLu8lTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：SourceCodester Web-based Pharmacy Product Management System
- **收录日期**：2025-04-19
- **PoC 状态**：Not yet public

## 描述

SourceCodester Web-based Pharmacy Product Management System是SourceCodester开源的一个基于 Web 的药房产品管理系统。 SourceCodester Web-based Pharmacy Product Management System 1.0版本存在命令注入漏洞，该漏洞源于对文件backup.php中参数txtdbname的错误操作导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-3729
- https://cert.kenet.or.ke/cve-2025-3729-sourcecodester-web-based-pharmacy-product-management-system-os-command-injection
- https://github.com/yaklang/IRifyScanResult/blob/main/Web-based%20Pharmacy%20Product%20Management%20System/rce_in_backup.md
- https://vuldb.com/?id.305075
- https://www.knowsafe.com/ti/info/0/995554
- https://www.sourcecodester.com/php/17883/web-based-product-alert-system.html
