---
title: D-Link DIR-823X 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: d-link
product: D-Link DIR-823X
published: '2025-10-01 00:05:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B6y1Ek0ewIeiviVxRepTUEJ0jspqTa595L7iaD-LJqc2MRXXMpLlMWVw96cpFgFKO0ptJ9-CY9R2UOan5g
references:
- https://www.ithome.com.tw/news/175346
- https://zeropath.com/blog/cve-2025-10123-dlink-dir823x-command-injection
- https://www.sentinelone.com/vulnerability-database/cve-2026-2082/
- https://www.akamai.com/blog/security-research/cve-2025-29635-mirai-campaign-targets-d-link-devices
- https://www.bleepingcomputer.com/news/security/new-mirai-campaign-exploits-rce-flaw-in-eol-d-link-routers/
- https://www.sentinelone.com/vulnerability-database/cve-2026-2175/
- https://github.com/DavCloudz/cve/blob/main/D-link/DIR_823X/DIR-823X%20V250416%20Command%20Execution%20Vulnerability.md
- https://www.knowsafe.com/ti/info/0/993265
- https://nvd.nist.gov/vuln/detail/CVE-2025-29635
---

# D-Link DIR-823X 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B6y1Ek0ewIeiviVxRepTUEJ0jspqTa595L7iaD-LJqc2MRXXMpLlMWVw96cpFgFKO0ptJ9-CY9R2UOan5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：D-Link DIR-823X
- **收录日期**：2025-10-01 00:05:07
- **PoC 状态**：Not yet public

## 描述

D-Link DIR-823X是中国友讯（D-Link）公司的一款无线路由器。 D-Link DIR-823X 250416版本存在命令注入漏洞，该漏洞源于文件/goform/delete_prohibiting中函数uci_del对参数delvalue的错误操作，可能导致远程命令注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ithome.com.tw/news/175346
- https://zeropath.com/blog/cve-2025-10123-dlink-dir823x-command-injection
- https://www.sentinelone.com/vulnerability-database/cve-2026-2082/
- https://www.akamai.com/blog/security-research/cve-2025-29635-mirai-campaign-targets-d-link-devices
- https://www.bleepingcomputer.com/news/security/new-mirai-campaign-exploits-rce-flaw-in-eol-d-link-routers/
- https://www.sentinelone.com/vulnerability-database/cve-2026-2175/
- https://github.com/DavCloudz/cve/blob/main/D-link/DIR_823X/DIR-823X%20V250416%20Command%20Execution%20Vulnerability.md
- https://www.knowsafe.com/ti/info/0/993265
- https://nvd.nist.gov/vuln/detail/CVE-2025-29635
