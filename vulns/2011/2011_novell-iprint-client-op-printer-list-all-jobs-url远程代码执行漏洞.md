---
title: Novell iPrint Client op-printer-list-all-jobs url远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Novell iPrint Client
published: '2011-06-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tayWs0m7OOOpe9rt32dVqpNz333dIPuJDE2SMF8DC3egZjSwQU-nRlp10susRlXNW8ihe5AyCMh6LRwDHtwPsyOmAD0GYpPizZ1XW39Tw0yucc7Rdq-A3fZTOnv2aGE
references:
- https://www.novell.com/support/kb/doc.php?id=7008726
- https://www.zerodayinitiative.com/advisories/ZDI-11-181/
- https://nvd.nist.gov/vuln/detail/CVE-2011-1707
- https://avd.aliyun.com/detail?id=AVD-2011-1708
- https://www.hkcert.org/security-bulletin/novell-iprint-client-multiple-vulnerabilities-2
- https://support.microfocus.com/kb/doc.php?id=7008708
- https://cve.org/CVERecord?id=CVE-2011-1707
---

# Novell iPrint Client op-printer-list-all-jobs url远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tayWs0m7OOOpe9rt32dVqpNz333dIPuJDE2SMF8DC3egZjSwQU-nRlp10susRlXNW8ihe5AyCMh6LRwDHtwPsyOmAD0GYpPizZ1XW39Tw0yucc7Rdq-A3fZTOnv2aGE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Novell iPrint Client
- **收录日期**：2011-06-10
- **PoC 状态**：Not yet public

## 描述

Novell iPrint打印解决方案允许用户向网络打印机发送文档。 Novell iPrint Client中存在远程代码执行漏洞。该漏洞位于由ActiveX和Netscape兼容浏览器插件使用的nipplib组件中，当处理来自用户指定的printer-url的op-printer-list-all-jobs参数时，该程序盲目地复制用户提供的数据到基于栈的固定长度缓冲区中。远程攻击者可利用此漏洞在浏览器上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.novell.com/support/kb/doc.php?id=7008726
- https://www.zerodayinitiative.com/advisories/ZDI-11-181/
- https://nvd.nist.gov/vuln/detail/CVE-2011-1707
- https://avd.aliyun.com/detail?id=AVD-2011-1708
- https://www.hkcert.org/security-bulletin/novell-iprint-client-multiple-vulnerabilities-2
- https://support.microfocus.com/kb/doc.php?id=7008708
- https://cve.org/CVERecord?id=CVE-2011-1707
