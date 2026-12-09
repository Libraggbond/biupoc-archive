---
title: IIS4 Exair示例站点拒绝服务攻击漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: IIS4 Exair
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YSFeHUUPc5kodz9wEJ8YPeCNBBU9KWlv3UoCCyejJoFKQsyscq9m3udDfliSLydFyEWNdtp4MciTw86OBg_sDjQVA94yVBDbtg
references:
- https://nvd.nist.gov/vuln/detail/cve-1999-0449
- https://www.checkpoint.com/advisory/cpai-2003-45/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=20337
- https://www.tenable.com/plugins/nessus/10002
- https://www.watchguard.com/SecurityPortal/ThreatDetail.aspx?rule_id=1054348&includedIn=Full
---

# IIS4 Exair示例站点拒绝服务攻击漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YSFeHUUPc5kodz9wEJ8YPeCNBBU9KWlv3UoCCyejJoFKQsyscq9m3udDfliSLydFyEWNdtp4MciTw86OBg_sDjQVA94yVBDbtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：IIS4 Exair
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

IIS4中存在拒绝服务攻击漏洞，远程攻击者通过直接访问其示例站点'ExAir'中的advsearch.asp，query.asp或search.asp可造成拒绝服务攻击(服务器资源耗尽)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-1999-0449
- https://www.checkpoint.com/advisory/cpai-2003-45/
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=20337
- https://www.tenable.com/plugins/nessus/10002
- https://www.watchguard.com/SecurityPortal/ThreatDetail.aspx?rule_id=1054348&includedIn=Full
