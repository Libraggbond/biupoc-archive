---
title: Novell GroupWise Messenger HTTP响应处理栈溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Novell GroupWise Messenger
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ASmBR7iLwruSzew_Y-7JA3VXXSZmQ0VIGzBtg_MOI3z3-cXJo4Ww4dBru7XszI56FdjMO5kFZMuO7k6CFpSUNGwMf-8VsvRcw5lDluF-GEq-Gh8-YA
references:
- https://advisories.checkpoint.com/defense/advisories/public/2010/cpai-2008-403.html/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:NOVELL:GWCLIENT-BOF.html
- https://www.watchguard.com/SecurityPortal/ThreatDetail.aspx?rule_id=1111269&includedIn=Full
- https://autoupdate.ngfw.forcepoint.com/download/dynup/1645-5242-RLNT.html
- https://services.netscreen.com/documentation/signatures
- https://www.cvedetails.com/cve/CVE-2008-2703/
- https://www.exploit-db.com/exploits/16814
- https://my.saintcorporation.com/cgi-bin/exploits.pl
- https://medium.com/faraday/novell-groupwise-messenger-client-gwim-remote-stack-overflow-47d005ac9b28
- https://app.opencve.io/cve/?page=3&product=groupwise&vendor=novell
---

# Novell GroupWise Messenger HTTP响应处理栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ASmBR7iLwruSzew_Y-7JA3VXXSZmQ0VIGzBtg_MOI3z3-cXJo4Ww4dBru7XszI56FdjMO5kFZMuO7k6CFpSUNGwMf-8VsvRcw5lDluF-GEq-Gh8-YA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Novell GroupWise Messenger
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

Novell GroupWise Messenger 产品存在栈缓冲区溢出漏洞。产品在处理畸形的HTTP响应的时候存在缺陷，攻击者可以借助恶意HTTP响应触发漏洞，来取得当前登录用户的权限进而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://advisories.checkpoint.com/defense/advisories/public/2010/cpai-2008-403.html/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:NOVELL:GWCLIENT-BOF.html
- https://www.watchguard.com/SecurityPortal/ThreatDetail.aspx?rule_id=1111269&includedIn=Full
- https://autoupdate.ngfw.forcepoint.com/download/dynup/1645-5242-RLNT.html
- https://services.netscreen.com/documentation/signatures
- https://www.cvedetails.com/cve/CVE-2008-2703/
- https://www.exploit-db.com/exploits/16814
- https://my.saintcorporation.com/cgi-bin/exploits.pl
- https://medium.com/faraday/novell-groupwise-messenger-client-gwim-remote-stack-overflow-47d005ac9b28
- https://app.opencve.io/cve/?page=3&product=groupwise&vendor=novell
