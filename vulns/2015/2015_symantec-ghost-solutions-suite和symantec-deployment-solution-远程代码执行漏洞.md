---
title: Symantec Ghost Solutions Suite和Symantec Deployment Solution 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Ghost
published: '2015-09-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tNqt25pCWXnCYtVzFzPVA2BxWW_rRQlSoVUcgNzfA-s4ppT-bjDi12MioXHsPh8cx0ZUN7xyDY_uBvr5wAgyBXteuIomdrfykYxQ-9cC5F_ZGGr1aXTCr0VoRREIpOY5-PM
references:
- https://nvd.nist.gov/vuln/detail/CVE-2015-5689
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/0/0/SYMSA1474
- https://nvd.nist.gov/vuln/detail/CVE-2018-18364
- https://github.com/advisories/GHSA-hx5j-f8q4-wj7h
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2012/msvr12-018
- https://www.broadcom.com/support/security-center/securityupdates/detail?fid=security_advisory&pvid=security_advisory&suid=20121010_00
- https://app.opencve.io/cve/?vendor=symantec
- https://knowledge.broadcom.com/external/article/157729/common-vulnerabilities-and-exposures-cve.html
---

# Symantec Ghost Solutions Suite和Symantec Deployment Solution 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tNqt25pCWXnCYtVzFzPVA2BxWW_rRQlSoVUcgNzfA-s4ppT-bjDi12MioXHsPh8cx0ZUN7xyDY_uBvr5wAgyBXteuIomdrfykYxQ-9cC5F_ZGGr1aXTCr0VoRREIpOY5-PM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Ghost
- **收录日期**：2015-09-21
- **PoC 状态**：Not yet public

## 描述

Symantec Ghost Solutions Suite（GSS）和Symantec Deployment Solution（DS）都是美国赛门铁克（Symantec）公司的产品。GSS是一套用于Windows和Linux系统中的企业级映像制作、部署和系统管理解决方案。DS是一套集成了Altiris技术且能够跨越所有硬件平台和操作系统类型进行操作系统部署、配置、电脑个性化迁移和软件部署的解决方案。 Symantec GSS 3.0 HF2 12.0.0.8010之前版本和Symantec DS 7.6 HF4 12.0.0.7045之前版本的Ghost Explorer Utility中的ghostexp.exe文件中存在安全漏洞，该漏洞源于程序访问array-element时没有正确执行sign-extend操作。远程攻击者可借助特制的Ghost镜像利用该漏洞执行任意代码，造成拒绝服务（应用程序崩溃），或获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2015-5689
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/0/0/SYMSA1474
- https://nvd.nist.gov/vuln/detail/CVE-2018-18364
- https://github.com/advisories/GHSA-hx5j-f8q4-wj7h
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2012/msvr12-018
- https://www.broadcom.com/support/security-center/securityupdates/detail?fid=security_advisory&pvid=security_advisory&suid=20121010_00
- https://app.opencve.io/cve/?vendor=symantec
- https://knowledge.broadcom.com/external/article/157729/common-vulnerabilities-and-exposures-cve.html
