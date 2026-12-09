---
title: Quest InTrust ‘AnnotateX.dll’ 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Rust
published: '2012-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oyV6-MWQlZU5nzVvvJ-2LpSTFpi-Wyz3eO3xEDp1i8Iz8CtbvXCjlwj5cqn9YZSLFKThj89rPtGbG4TudQZv-3H2tJGdk26bvl4mF82J50c1KyI
references:
- https://www.exploit-db.com/exploits/18674
- https://nvd.nist.gov/vuln/detail/CVE-2012-5896
- https://www.cvedetails.com/cve/CVE-2012-5896/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/74448
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ACTIVEX:QUEST-RCE.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26615
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/browser/intrust_annotatex_add.rb
---

# Quest InTrust ‘AnnotateX.dll’ 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oyV6-MWQlZU5nzVvvJ-2LpSTFpi-Wyz3eO3xEDp1i8Iz8CtbvXCjlwj5cqn9YZSLFKThj89rPtGbG4TudQZv-3H2tJGdk26bvl4mF82J50c1KyI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Rust
- **收录日期**：2012-11-18
- **PoC 状态**：Not yet public

## 描述

Quest InTrust 10.4.0.853版本和早期版本中存在远程代码执行漏洞，该漏洞源于对用户提供的数据未经充分的边界检查。远程攻击者可利用该漏洞在使用ActiveX控件的应用程序（典型如Internet Explorer）上下文中执行任意代码，攻击失败可能导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/18674
- https://nvd.nist.gov/vuln/detail/CVE-2012-5896
- https://www.cvedetails.com/cve/CVE-2012-5896/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/74448
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ACTIVEX:QUEST-RCE.html
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26615
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/browser/intrust_annotatex_add.rb
