---
title: Rsync 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: Rsync
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-ax79VujLZpG8aVZUooEhdcFT5_HoZXFksv2lZ9sDeh0voQ0BtA7hftdMJnQgvxVD178
references:
- https://blog.nsfocus.net/cve-2024-12084-cve-2024-12085/
- https://www.anquanke.com/post/id/303567
- https://zhuanlan.zhihu.com/p/19503086616
- https://www.deepin.org/zh/rsync-vulnerability-announcement/
- https://nsfocusglobal.com/rsync-buffer-overflow-and-information-disclosure-vulnerability-cve-2024-12084-cve-2024-12085-notification/
- https://github.com/google/security-research/security/advisories/GHSA-p5pg-x43v-mvqj
- https://nvd.nist.gov/vuln/detail/CVE-2024-12085
- https://www.sentinelone.com/vulnerability-database/cve-2024-12085/
- https://kb.cert.org/vuls/id/952657
- https://www.runzero.com/blog/rsync/
---

# Rsync 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-ax79VujLZpG8aVZUooEhdcFT5_HoZXFksv2lZ9sDeh0voQ0BtA7hftdMJnQgvxVD178) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Rsync
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.nsfocus.net/cve-2024-12084-cve-2024-12085/
- https://www.anquanke.com/post/id/303567
- https://zhuanlan.zhihu.com/p/19503086616
- https://www.deepin.org/zh/rsync-vulnerability-announcement/
- https://nsfocusglobal.com/rsync-buffer-overflow-and-information-disclosure-vulnerability-cve-2024-12084-cve-2024-12085-notification/
- https://github.com/google/security-research/security/advisories/GHSA-p5pg-x43v-mvqj
- https://nvd.nist.gov/vuln/detail/CVE-2024-12085
- https://www.sentinelone.com/vulnerability-database/cve-2024-12085/
- https://kb.cert.org/vuls/id/952657
- https://www.runzero.com/blog/rsync/
