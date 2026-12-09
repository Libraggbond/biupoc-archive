---
title: 'kentico-13-auth-bypass-wt-2025-0011: Kentico Xperience 13 CMS - Staging Service Authentication Bypass (WT-2025-0011)'
cve: ''
severity: ''
type: ''
vendor: ''
product: Kentico Xperience 13 CMS
published: '2025-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1cNc5xYEikox8TvDu3YoK06MIfKfv4sLQCeK3mlPk-bDtfnFyLsmxSNNxNXkopatdwlDA3W6HcZvEV-R6-YElWk-eWUs7rAFUXd0A0UpTadEKojczmOeCQ5Tkz_vOCMeoMUg2T6sklvCTYSpN1Ef5IT2zYxClGHb
references:
- https://github.com/watchtowrlabs/kentico-xperience13-AuthBypass-wt-2025-0011
- https://labs.watchtowr.com/bypassing-authentication-like-its-the-90s-pre-auth-rce-chain-s-in-kentico-xperience-cms/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2747
- https://www.vulncheck.com/advisories/kentico-xperience-staging-sync-server-none-password-type-authentication-bypass
- https://www.ionix.io/blog/authentication-bypass-vulnerabilities-cve-2025-2746-cve-2025-2747/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2746
- https://cybersecuritynews.com/kentico-authentication-bypass-vulnerability/
- https://docs.kentico.com/documentation/security-advisories
- https://devnet.kentico.com/download/hotfixes
- https://www.rapid7.com/db/vulnerabilities/kentico-xperience-cve-2025-2747/
---

# kentico-13-auth-bypass-wt-2025-0011: Kentico Xperience 13 CMS - Staging Service Authentication Bypass (WT-2025-0011)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1cNc5xYEikox8TvDu3YoK06MIfKfv4sLQCeK3mlPk-bDtfnFyLsmxSNNxNXkopatdwlDA3W6HcZvEV-R6-YElWk-eWUs7rAFUXd0A0UpTadEKojczmOeCQ5Tkz_vOCMeoMUg2T6sklvCTYSpN1Ef5IT2zYxClGHb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Kentico Xperience 13 CMS
- **收录日期**：2025-08-01
- **PoC 状态**：Not yet public

## 描述

Before Kentico Xperience 13 Hotfix 173, this vulnerability can be exploited with any username provided. For Hotfix >= 173 and < 178, this vulnerability can be exploited only if you provide a valid Staging Service username (default: admin)

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/watchtowrlabs/kentico-xperience13-AuthBypass-wt-2025-0011
- https://labs.watchtowr.com/bypassing-authentication-like-its-the-90s-pre-auth-rce-chain-s-in-kentico-xperience-cms/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2747
- https://www.vulncheck.com/advisories/kentico-xperience-staging-sync-server-none-password-type-authentication-bypass
- https://www.ionix.io/blog/authentication-bypass-vulnerabilities-cve-2025-2746-cve-2025-2747/
- https://nvd.nist.gov/vuln/detail/CVE-2025-2746
- https://cybersecuritynews.com/kentico-authentication-bypass-vulnerability/
- https://docs.kentico.com/documentation/security-advisories
- https://devnet.kentico.com/download/hotfixes
- https://www.rapid7.com/db/vulnerabilities/kentico-xperience-cve-2025-2747/
