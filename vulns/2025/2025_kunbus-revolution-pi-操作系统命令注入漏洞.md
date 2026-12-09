---
title: KUNBUS Revolution Pi 操作系统命令注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: KUNBUS Revolution Pi
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xFveguOYlCOblzn_fwIBYACUbHIlA-xK99fYWunNgjp2aJCqeWYHcNJ0_qMWNjH15Jgv9apFBP0BLkv5vALrXPq-abjAENu35qauionc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-8684
- https://www.ioactive.com/wp-content/uploads/2025/05/IOA-SecAdvisory-KUNBUS-Revolution-Pi.pdf
- https://www.nsfocus.net/vulndb/117807
- https://www.pentestpartners.com/security-blog/rces-and-more-in-the-kunbus-gmbh-revolution-pi-plc/
- https://www.incibe.es/en/incibe-cert/notices/aviso-sci/multiple-vulnerabilities-kunbus-gmbhs-revolution-pi
- https://vuldb.com/?id.295099
- https://revolutionpi.com/en/support/security-advisories/kunbus-2024-0000001
- https://revolutionpi.com/en/support/security-advisories
---

# KUNBUS Revolution Pi 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xFveguOYlCOblzn_fwIBYACUbHIlA-xK99fYWunNgjp2aJCqeWYHcNJ0_qMWNjH15Jgv9apFBP0BLkv5vALrXPq-abjAENu35qauionc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：KUNBUS Revolution Pi
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

KUNBUS Revolution Pi是KUNBUS公司的一款基于 Raspberry Pi 的开放式、模块化且经济高效的工业 PC。 KUNBUS Revolution Pi存在操作系统命令注入漏洞，该漏洞源于php/dal.php端点的arrSaveConfig参数包含一个操作系统命令注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-8684
- https://www.ioactive.com/wp-content/uploads/2025/05/IOA-SecAdvisory-KUNBUS-Revolution-Pi.pdf
- https://www.nsfocus.net/vulndb/117807
- https://www.pentestpartners.com/security-blog/rces-and-more-in-the-kunbus-gmbh-revolution-pi-plc/
- https://www.incibe.es/en/incibe-cert/notices/aviso-sci/multiple-vulnerabilities-kunbus-gmbhs-revolution-pi
- https://vuldb.com/?id.295099
- https://revolutionpi.com/en/support/security-advisories/kunbus-2024-0000001
- https://revolutionpi.com/en/support/security-advisories
