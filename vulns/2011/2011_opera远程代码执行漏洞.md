---
title: Opera远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Opera
published: '2011-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3wY_xQ-B5DkCxKzxJYSnZz_WvlVtR53nOWlmUMh4HLWfJLOi7ajg9EOCB4_kuinAQ4R2DtJSrvI
references:
- https://www.securityweek.com/remote-code-execution-vulnerability-found-in-opera-file-sharing-feature/
- https://labs.guard.io/myflaw-cross-platform-0-day-rce-vulnerability-discovered-in-operas-browsers-099361a808ab
- https://medium.com/@guardiosecurity/myflaw-cross-platform-0-day-rce-vulnerability-discovered-in-operas-browsers-099361a808ab
- https://www.assetnote.io/resources/research/advisory-oracle-opera-pre-auth-rce-cve-2023-21932
- https://www.hkcert.org/tc/security-bulletin/opera-browser-remote-code-execution-and-spoofing-vulnerabilities
- https://qkl.seebug.org/vuldb/ssvid-4181
- https://www.darkrelay.com/post/opera-zero-day-rce-vulnerability
- https://blogs.opera.com/security/2021/09/8000-bug-bounty-highlight-xss-to-rce-in-the-opera-browser/
- https://www.hkcert.org/security-bulletin/opera-browser-code-execution-and-security-bypass-vulnerabilities
- https://app.opencve.io/cve/?vendor=opera
---

# Opera远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3wY_xQ-B5DkCxKzxJYSnZz_WvlVtR53nOWlmUMh4HLWfJLOi7ajg9EOCB4_kuinAQ4R2DtJSrvI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Opera
- **收录日期**：2011-07-01
- **PoC 状态**：Not yet public

## 描述

Opera是挪威欧朋（Opera Software）公司所开发的一款Web浏览器，它支持多窗口浏览、可定制用户界面等。 Opera 11.11之前版本不能正确执行FRAMESET元素。远程攻击者可借助与网页卸载有关的向量执行任意代码或导致拒绝服务（内存破坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.securityweek.com/remote-code-execution-vulnerability-found-in-opera-file-sharing-feature/
- https://labs.guard.io/myflaw-cross-platform-0-day-rce-vulnerability-discovered-in-operas-browsers-099361a808ab
- https://medium.com/@guardiosecurity/myflaw-cross-platform-0-day-rce-vulnerability-discovered-in-operas-browsers-099361a808ab
- https://www.assetnote.io/resources/research/advisory-oracle-opera-pre-auth-rce-cve-2023-21932
- https://www.hkcert.org/tc/security-bulletin/opera-browser-remote-code-execution-and-spoofing-vulnerabilities
- https://qkl.seebug.org/vuldb/ssvid-4181
- https://www.darkrelay.com/post/opera-zero-day-rce-vulnerability
- https://blogs.opera.com/security/2021/09/8000-bug-bounty-highlight-xss-to-rce-in-the-opera-browser/
- https://www.hkcert.org/security-bulletin/opera-browser-code-execution-and-security-bypass-vulnerabilities
- https://app.opencve.io/cve/?vendor=opera
