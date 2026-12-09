---
title: Microsoft Windows Kernel .fon字体文件远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Windows
published: '2011-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lfoSjRKCpmp-1hCoZKkCH6Pw4GANwEKBsU0rgBwOt_7nwE_KxqkrGdfKR-YhXyKLm37G2pcBt-JJ_25-o0UjGdvNCoxm0X0gJSLNe6DrlwbM99zijDNWw2AZnJs
references:
- https://cve.imfht.com/detail/CVE-2011-2003
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-077
- https://www.kb.cert.org/vuls/id/619281
- https://www.tenable.com/plugins/nessus/56451
- https://www.exploit-db.com/exploits/47484
- https://projectzero.google/2016/06/a-year-of-windows-kernel-font-fuzzing-1_27.html
---

# Microsoft Windows Kernel .fon字体文件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lfoSjRKCpmp-1hCoZKkCH6Pw4GANwEKBsU0rgBwOt_7nwE_KxqkrGdfKR-YhXyKLm37G2pcBt-JJ_25-o0UjGdvNCoxm0X0gJSLNe6DrlwbM99zijDNWw2AZnJs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Windows
- **收录日期**：2011-10-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows XP是美国微软（Microsoft）公司开发和维护的一套供个人电脑使用的操作系统。 Microsoft Windows XP SP2和SP3版本, Windows Server 2003 SP2版本, Windows Vista SP2版本, Windows Server 2008 SP2, R2和R2 SP1版本以及Windows 7 Gold和SP1版本中的kernel-mode驱动的win32k.sys在.fon字体文件的处理上存在远程代码执行漏洞。远程攻击者可利用此漏洞以内核权限执行任意代码，导致完全控制受影响计算机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-2003
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-077
- https://www.kb.cert.org/vuls/id/619281
- https://www.tenable.com/plugins/nessus/56451
- https://www.exploit-db.com/exploits/47484
- https://projectzero.google/2016/06/a-year-of-windows-kernel-font-fuzzing-1_27.html
