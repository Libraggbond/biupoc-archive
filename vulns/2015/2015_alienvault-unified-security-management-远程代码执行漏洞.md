---
title: AlienVault Unified Security Management 远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: AlienVault Unified Security Management
published: '2015-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AbO_Kf5V-GHpNLJjsLC520gwQEKUHaD6V-9q6lOo8Pyn_no94P6T75f-H8n78Pq6NBWYa0Ws4R4QFDFwwTGn1F6gqCuV8-uiDzOQDC3P43qtJpmyxcl4YDEN
references:
- https://www.netentsec.com/support/show-loopholeupgrade-2463.html
- http://www.linuxidc.com/Linux/2015-05/117064.htm
- https://nvd.nist.gov/vuln/detail/CVE-2015-3446
- https://www.zerodayinitiative.com/advisories/ZDI-16-504/
- https://www.rapid7.com/db/modules/exploit/linux/http/alienvault_exec/
- https://www.exploit-db.com/exploits/41424
- https://www.zerodayinitiative.com/advisories/ZDI-15-161/
- https://nvd.nist.gov/vuln/detail/CVE-2016-8582
- https://www.exploit-db.com/exploits/42988
- https://www1.szu.edu.cn/nc/view.asp?id=502
- https://security.zone.ci/aliyun/ali_nvd/155032.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-7279
- https://www.rcesecurity.com/2017/10/cve-2017-14956-alienvault-usm-leaks-sensitive-compliance-information-via-csrf/
- https://www.zerodayinitiative.com/advisories/ZDI-17-492/
---

# AlienVault Unified Security Management 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AbO_Kf5V-GHpNLJjsLC520gwQEKUHaD6V-9q6lOo8Pyn_no94P6T75f-H8n78Pq6NBWYa0Ws4R4QFDFwwTGn1F6gqCuV8-uiDzOQDC3P43qtJpmyxcl4YDEN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：AlienVault Unified Security Management
- **收录日期**：2015-05-01
- **PoC 状态**：Not yet public

## 描述

AlienVault Unified Security Management（USM）是美国AlienVault公司的一套提供了安全监控、安全事件管理和报告、威胁感知系统等功能的安全管理平台。Framework Daemon是其中的一套框架守护进程。 AlienVault USM 4.15之前版本的Framework Daemon中存在安全漏洞。远程攻击者可借助特制的插件配置文件（.cfg）利用该漏洞执行任意Python代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.netentsec.com/support/show-loopholeupgrade-2463.html
- http://www.linuxidc.com/Linux/2015-05/117064.htm
- https://nvd.nist.gov/vuln/detail/CVE-2015-3446
- https://www.zerodayinitiative.com/advisories/ZDI-16-504/
- https://www.rapid7.com/db/modules/exploit/linux/http/alienvault_exec/
- https://www.exploit-db.com/exploits/41424
- https://www.zerodayinitiative.com/advisories/ZDI-15-161/
- https://nvd.nist.gov/vuln/detail/CVE-2016-8582
- https://www.exploit-db.com/exploits/42988
- https://www1.szu.edu.cn/nc/view.asp?id=502
- https://security.zone.ci/aliyun/ali_nvd/155032.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-7279
- https://www.rcesecurity.com/2017/10/cve-2017-14956-alienvault-usm-leaks-sensitive-compliance-information-via-csrf/
- https://www.zerodayinitiative.com/advisories/ZDI-17-492/
