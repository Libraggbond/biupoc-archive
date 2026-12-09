---
title: SysAid XXE 漏洞
cve: ''
severity: 中危
type: XXE
vendor: sysaid
product: SysAid
published: '2025-05-10 00:18:26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zfe3K2nGyEAlBOYvVhPHi3g73FNr6CdcWTUWHDKQM3ggC5HD3RobuZU
references:
- https://labs.watchtowr.com/sysowned-your-friendly-rce-support-ticket/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2775
- https://www.sonicwall.com/blog/critical-sysaid-xxe-vulnerabilities-expose-systems-to-remote-exploitation-cve-2025-2775-2777-
- https://documentation.sysaid.com/docs/24-40-60
- https://www.ionix.io/blog/sysaid-on-prem-xml-external-entity-vulnerability-cve-2025-2775/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2025-2775-cve-2025-2776-sysaid-on-prem-xxe-vulnerabilities
- https://thehackernews.com/2025/07/cisa-warns-sysaid-flaws-under-active.html
- https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-exploiting-sysaid-vulnerabilities-in-attacks/
- https://www.tenablecloud.cn/plugins/nessus/235661
- https://cn-sec.com/archives/4040699.html
---

# SysAid XXE 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zfe3K2nGyEAlBOYvVhPHi3g73FNr6CdcWTUWHDKQM3ggC5HD3RobuZU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：SysAid
- **收录日期**：2025-05-10 00:18:26
- **PoC 状态**：Not yet public

## 描述

SysAid On-Prem是以色列SysAid公司的一个本地化部署的IT服务管理(ITSM)平台。 SysAid On-Prem 23.3.40及之前版本存在安全漏洞，该漏洞源于Server URL处理功能中存在未经验证的XML外部实体漏洞，可能导致管理员账户接管和任意文件读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://labs.watchtowr.com/sysowned-your-friendly-rce-support-ticket/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2775
- https://www.sonicwall.com/blog/critical-sysaid-xxe-vulnerabilities-expose-systems-to-remote-exploitation-cve-2025-2775-2777-
- https://documentation.sysaid.com/docs/24-40-60
- https://www.ionix.io/blog/sysaid-on-prem-xml-external-entity-vulnerability-cve-2025-2775/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2025-2775-cve-2025-2776-sysaid-on-prem-xxe-vulnerabilities
- https://thehackernews.com/2025/07/cisa-warns-sysaid-flaws-under-active.html
- https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-exploiting-sysaid-vulnerabilities-in-attacks/
- https://www.tenablecloud.cn/plugins/nessus/235661
- https://cn-sec.com/archives/4040699.html
