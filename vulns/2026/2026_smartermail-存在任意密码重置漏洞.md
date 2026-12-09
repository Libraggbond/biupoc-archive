---
title: SmarterMail 存在任意密码重置漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: SmarterMail
published: '2026-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1TnDBTRZuFm0-QghBfmePiwl1OaUwmCh4bIFHBQdxYy6d2Xy17tkxq5S1CUKmNsGBpw0bujCn1fq_abSMTW9Gi9ibYuw
references:
- https://labs.watchtowr.com/attackers-with-decompilers-strike-again-smartertools-smartermail-wt-2026-0001-auth-bypass/
- https://cloud.tencent.com/developer/article/2631609
- https://zhuanlan.zhihu.com/p/1997751124111942608
- https://www.vulncheck.com/advisories/smartertools-smartermail-authentication-bypass-via-password-reset-api
- https://www.sentinelone.com/vulnerability-database/cve-2026-23760/
- https://www.cyfirma.com/research/cve-2026-23760-smartertools-smartermail-authentication-bypass-vulnerability/
- https://cloud.tencent.com/developer/article/2624365
- https://nvd.nist.gov/vuln/detail/CVE-2026-23760
- https://thehackernews.com/2026/01/smartermail-auth-bypass-exploited-in.html
- https://portal.smartertools.com/community/a97712/smartermail-administrator-password-reset-read-this-cve-2026-23760.aspx
---

# SmarterMail 存在任意密码重置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1TnDBTRZuFm0-QghBfmePiwl1OaUwmCh4bIFHBQdxYy6d2Xy17tkxq5S1CUKmNsGBpw0bujCn1fq_abSMTW9Gi9ibYuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：SmarterMail
- **收录日期**：2026-01-22
- **PoC 状态**：Not yet public

## 描述

SmarterMail 存在任意密码重置漏洞，攻击者可以通过该漏洞重置任意管理员密码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://labs.watchtowr.com/attackers-with-decompilers-strike-again-smartertools-smartermail-wt-2026-0001-auth-bypass/
- https://cloud.tencent.com/developer/article/2631609
- https://zhuanlan.zhihu.com/p/1997751124111942608
- https://www.vulncheck.com/advisories/smartertools-smartermail-authentication-bypass-via-password-reset-api
- https://www.sentinelone.com/vulnerability-database/cve-2026-23760/
- https://www.cyfirma.com/research/cve-2026-23760-smartertools-smartermail-authentication-bypass-vulnerability/
- https://cloud.tencent.com/developer/article/2624365
- https://nvd.nist.gov/vuln/detail/CVE-2026-23760
- https://thehackernews.com/2026/01/smartermail-auth-bypass-exploited-in.html
- https://portal.smartertools.com/community/a97712/smartermail-administrator-password-reset-read-this-cve-2026-23760.aspx
