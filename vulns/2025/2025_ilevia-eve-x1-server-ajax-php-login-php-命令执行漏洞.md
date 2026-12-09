---
title: Ilevia EVE X1 Server /ajax/php/login.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Ilevia EVE X1 Server
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iWHZi2_-NwLROZKuGJVFtNkkA5VLPciHXcdshbQpfsM4fF11z_t_vDZmw2a5vBS1-TUBcrmIIJpxauCqNr-nLvt_6n_xQ-tglr_n0CL14Pg7SkU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-34184
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://fortiguard.fortinet.com/encyclopedia/ips/58761
- https://www.exploit-db.com/exploits/52437
- https://cve.imfht.com/detail/CVE-2025-34184?lang=en
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://www.cve.org/CVERecord?id=CVE-2025-34184
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-60738
- https://packetstorm.news/files/id/207717/
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-neuro-code-unauth-code-injection
---

# Ilevia EVE X1 Server /ajax/php/login.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iWHZi2_-NwLROZKuGJVFtNkkA5VLPciHXcdshbQpfsM4fF11z_t_vDZmw2a5vBS1-TUBcrmIIJpxauCqNr-nLvt_6n_xQ-tglr_n0CL14Pg7SkU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

Ilevia EVE X1 Server 是一款智能家居管理系统。该漏洞存在于 login.php 文件中，攻击者可以通过发送特制的请求，利用命令注入漏洞执行任意命令，可能导致服务器被完全控制、数据泄露和系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-34184
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://fortiguard.fortinet.com/encyclopedia/ips/58761
- https://www.exploit-db.com/exploits/52437
- https://cve.imfht.com/detail/CVE-2025-34184?lang=en
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://www.cve.org/CVERecord?id=CVE-2025-34184
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-60738
- https://packetstorm.news/files/id/207717/
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-neuro-code-unauth-code-injection
