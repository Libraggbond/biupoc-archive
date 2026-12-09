---
title: SFTPGo 操作系统命令注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: FTP
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ejCuRC4hmDzLY1yzWe1rzLyetz0I9ceZAjiG9uj803zmOeDRj41vgcSahRmwF5kJ6PfSbmdtGjPF_Yp1Wo_PHA
references:
- https://cve.imfht.com/detail/CVE-2025-24366
- https://www.knowsafe.com/ti/info/0/993236
- https://nvd.nist.gov/vuln/detail/CVE-2025-24366
- https://github.com/advisories/GHSA-vj7w-3m8c-6vpx
- https://www.sentinelone.com/vulnerability-database/cve-2025-24366/
- https://github.com/drakkan/sftpgo/security/advisories/GHSA-vj7w-3m8c-6vpx
- https://vuldb.com/vuln/295035
- https://access.redhat.com/security/cve/cve-2025-24366
- https://vulert.com/vuln-db/CVE-2025-24366
- https://github.com/advisories/GHSA-49cc-xrjf-9qf7
---

# SFTPGo 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ejCuRC4hmDzLY1yzWe1rzLyetz0I9ceZAjiG9uj803zmOeDRj41vgcSahRmwF5kJ6PfSbmdtGjPF_Yp1Wo_PHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：FTP
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

SFTPGo是意大利Nicola Murino个人开发者的一个功能齐全且高度可配置的 SFTP 服务器。 SFTPGo存在操作系统命令注入漏洞，该漏洞源于缺少对rsync命令的清理，允许远程用户读取或写入文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24366
- https://www.knowsafe.com/ti/info/0/993236
- https://nvd.nist.gov/vuln/detail/CVE-2025-24366
- https://github.com/advisories/GHSA-vj7w-3m8c-6vpx
- https://www.sentinelone.com/vulnerability-database/cve-2025-24366/
- https://github.com/drakkan/sftpgo/security/advisories/GHSA-vj7w-3m8c-6vpx
- https://vuldb.com/vuln/295035
- https://access.redhat.com/security/cve/cve-2025-24366
- https://vulert.com/vuln-db/CVE-2025-24366
- https://github.com/advisories/GHSA-49cc-xrjf-9qf7
