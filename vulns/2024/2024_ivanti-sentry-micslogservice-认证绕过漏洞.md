---
title: Ivanti Sentry MICSLogService 认证绕过漏洞
cve: ''
severity: 高危
type: Other
vendor: ''
product: Sentry
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AikwKurGVIHfQgvom1OMTx58tpo6Jh3ZFby8YQZ76WXlxyAiWcHKW4TmG1Es16cKcWmu73rVG_iN0fVsN9Haj3dfauhb7eW8rx8
references:
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/ivanti_sentry_misc_log_service.rb
- https://horizon3.ai/attack-research/attack-blogs/ivanti-sentry-authentication-bypass-cve-2023-38035-deep-dive/
- https://www.synacktiv.com/advisories/ivanti-sentry-mobileiron-sentry-unauthenticated-remote-code-execution
- https://attackerkb.com/topics/lcHVRCj2l4/cve-2023-38035
- https://www.rapid7.com/db/modules/exploit/linux/http/ivanti_sentry_misc_log_service/
- https://hub.ivanti.com/s/article/KB-API-Authentication-Bypass-on-Sentry-Administrator-Interface-CVE-2023-38035
- https://www.ivanti.com/blog/cve-2023-38035-vulnerability-affecting-ivanti-sentry
- https://research.splunk.com/deprecated/b8e0d1cf-e6a8-4d46-a5ae-aebe18ead8f8/
- https://www.tenable.com/plugins/nessus/180172
---

# Ivanti Sentry MICSLogService 认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AikwKurGVIHfQgvom1OMTx58tpo6Jh3ZFby8YQZ76WXlxyAiWcHKW4TmG1Es16cKcWmu73rVG_iN0fVsN9Haj3dfauhb7eW8rx8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Other
- **影响产品**：Sentry
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

Ivanti Sentry MICSLogService存在认证绕过漏洞。此漏洞是由于对传入的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/ivanti_sentry_misc_log_service.rb
- https://horizon3.ai/attack-research/attack-blogs/ivanti-sentry-authentication-bypass-cve-2023-38035-deep-dive/
- https://www.synacktiv.com/advisories/ivanti-sentry-mobileiron-sentry-unauthenticated-remote-code-execution
- https://attackerkb.com/topics/lcHVRCj2l4/cve-2023-38035
- https://www.rapid7.com/db/modules/exploit/linux/http/ivanti_sentry_misc_log_service/
- https://hub.ivanti.com/s/article/KB-API-Authentication-Bypass-on-Sentry-Administrator-Interface-CVE-2023-38035
- https://www.ivanti.com/blog/cve-2023-38035-vulnerability-affecting-ivanti-sentry
- https://research.splunk.com/deprecated/b8e0d1cf-e6a8-4d46-a5ae-aebe18ead8f8/
- https://www.tenable.com/plugins/nessus/180172
