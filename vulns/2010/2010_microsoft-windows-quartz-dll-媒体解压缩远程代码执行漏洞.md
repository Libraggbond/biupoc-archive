---
title: Microsoft Windows 'Quartz.dll'媒体解压缩远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Uwhn3lS62yyJwy5NPPQXwtnpKbqMCm9IZEg6mFX1Okyf2Uj-XVI65wMUzfhm5b_8SYSgfElC3VcYoReHImjRVnZWOjpktSaknMiFDpTMvhlET9p3pj1sA6WNAftSefZN
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-028
- https://www.syue.com/News/Bug/8970.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-011
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-033
- https://www.microsoft.com/en-us/msrc/blog/2009/05/new-vulnerability-in-quartz-dll-quicktime-parsing
- https://nvd.nist.gov/vuln/detail/CVE-2009-1538
- https://nvd.nist.gov/vuln/detail/CVE-2010-1879
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-011
- https://nvd.nist.gov/vuln/detail/CVE-2003-0346
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-055
---

# Microsoft Windows 'Quartz.dll'媒体解压缩远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Uwhn3lS62yyJwy5NPPQXwtnpKbqMCm9IZEg6mFX1Okyf2Uj-XVI65wMUzfhm5b_8SYSgfElC3VcYoReHImjRVnZWOjpktSaknMiFDpTMvhlET9p3pj1sA6WNAftSefZN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

DirectShow; Windows Media Format Runtime; Media Encoder; 以及 Asycfilt.dll COM组件的Quartz.dll存在未明漏洞，远程攻击者可利用含有特制压缩数据的媒体文件执行任意代码，即"媒体解压缩漏洞"。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-028
- https://www.syue.com/News/Bug/8970.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-011
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-033
- https://www.microsoft.com/en-us/msrc/blog/2009/05/new-vulnerability-in-quartz-dll-quicktime-parsing
- https://nvd.nist.gov/vuln/detail/CVE-2009-1538
- https://nvd.nist.gov/vuln/detail/CVE-2010-1879
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2009/ms09-011
- https://nvd.nist.gov/vuln/detail/CVE-2003-0346
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-055
