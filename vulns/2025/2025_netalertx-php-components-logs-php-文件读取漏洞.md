---
title: NetAlertX /php/components/logs.php 文件读取漏洞
cve: ''
severity: 严重
type: 任意文件读取
vendor: netalertx
product: NetAlertX
published: '2025-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SB4kvfdOjSVvHieedbGFo1V1JOAVUahxkPAWOWuugrA04Ni2wHal_OycDSFYmkSSvI8ODNx48Dsa5UQgh4PS3AXMQoK4nja9BdDStlA
references:
- https://www.ddpoc.com/DVB-2025-9054.html
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/netalertx_file_read/
- https://rhinosecuritylabs.com/research/cve-2024-46506-rce-in-netalertx/
- https://github.com/advisories/GHSA-h96f-qxw6-vq8x
- https://nvd.nist.gov/vuln/detail/CVE-2024-48766
- https://github.com/rapid7/metasploit-framework/blob/master/modules/auxiliary/scanner/http/netalertx_file_read.rb
---

# NetAlertX /php/components/logs.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SB4kvfdOjSVvHieedbGFo1V1JOAVUahxkPAWOWuugrA04Ni2wHal_OycDSFYmkSSvI8ODNx48Dsa5UQgh4PS3AXMQoK4nja9BdDStlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件读取
- **影响产品**：NetAlertX
- **收录日期**：2025-04-08
- **PoC 状态**：Not yet public

## 描述

NetAlertX版本v24.7.18-v24.9.12中发现了一个文件读取漏洞，/php/components/logs.php接口处存在文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件），导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9054.html
- https://www.rapid7.com/db/modules/auxiliary/scanner/http/netalertx_file_read/
- https://rhinosecuritylabs.com/research/cve-2024-46506-rce-in-netalertx/
- https://github.com/advisories/GHSA-h96f-qxw6-vq8x
- https://nvd.nist.gov/vuln/detail/CVE-2024-48766
- https://github.com/rapid7/metasploit-framework/blob/master/modules/auxiliary/scanner/http/netalertx_file_read.rb
