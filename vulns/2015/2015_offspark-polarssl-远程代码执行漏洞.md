---
title: Offspark PolarSSL 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: ssl
published: '2015-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-ZXtnCUshFcMqfxtlQaMItxF9nS8IToTvsb6KOo-LuKa0cKUi9wvnedVPV-CSf5vBhUa1GB8--idS14tYrFiMWouZ-Vv
references:
- https://mbed-tls.readthedocs.io/en/latest/security-advisories/polarssl-security-advisory-2014-04/
- https://news.softpedia.com/news/PolarSSL-Library-Vulnerable-to-Remote-Code-Execution-470641.shtml
- https://www.securityweek.com/high-severity-vulnerability-found-polarssl-library/
- https://cve.imfht.com/detail/CVE-2014-9744
- https://www.tenable.com/plugins/nessus/81047
- https://bugzilla.redhat.com/show_bug.cgi?id=1184028
- https://vulners.com/cve/CVE-2015-1182
- https://www.certifiedsecure.com/polarssl-advisory/
---

# Offspark PolarSSL 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-ZXtnCUshFcMqfxtlQaMItxF9nS8IToTvsb6KOo-LuKa0cKUi9wvnedVPV-CSf5vBhUa1GB8--idS14tYrFiMWouZ-Vv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：ssl
- **收录日期**：2015-01-28
- **PoC 状态**：Not yet public

## 描述

Offspark PolarSSL是荷兰Offspark公司的一个SSL加密库。该库具有便于移植和集成的特点。 Offspark PolarSSL 1.0版本至1.2.12版本和1.3.x版本至1.3.9版本的library/asn1parse.c文件中的‘asn1_get_sequence_of’函数存在安全漏洞，该漏洞源于程序没有正确初始化asn1_sequence链表中的指针。远程攻击者可借助证书中特制的ASN.1序列利用该漏洞造成拒绝服务（崩溃），或执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mbed-tls.readthedocs.io/en/latest/security-advisories/polarssl-security-advisory-2014-04/
- https://news.softpedia.com/news/PolarSSL-Library-Vulnerable-to-Remote-Code-Execution-470641.shtml
- https://www.securityweek.com/high-severity-vulnerability-found-polarssl-library/
- https://cve.imfht.com/detail/CVE-2014-9744
- https://www.tenable.com/plugins/nessus/81047
- https://bugzilla.redhat.com/show_bug.cgi?id=1184028
- https://vulners.com/cve/CVE-2015-1182
- https://www.certifiedsecure.com/polarssl-advisory/
