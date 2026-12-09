---
title: Microsoft Internet Explorer Developer Toolbar HTML元素远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer Developer Toolbar
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V0wAFPmFT2sWZ4Pjns12bJVGXvG_t2abCBz3P3c_y7KiHrsg0rKTfgY-sCnhYna0rVvaxKVurKNsygEj5T3cI75JT-_Q0iXyBCNifcelYzZM-nEgn54yNMHNtsPEGkTrIKXyW7u7ZyU-
references:
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-037
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:IE:DEV-TOOLBAR-RCE.html
- https://advisories.checkpoint.com/defense/advisories/public/2012/cpai-12-juno.html/
- https://nvd.nist.gov/vuln/detail/CVE-2012-1874
- http://zone.ci/vulns/ys/310973.html
---

# Microsoft Internet Explorer Developer Toolbar HTML元素远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V0wAFPmFT2sWZ4Pjns12bJVGXvG_t2abCBz3P3c_y7KiHrsg0rKTfgY-sCnhYna0rVvaxKVurKNsygEj5T3cI75JT-_Q0iXyBCNifcelYzZM-nEgn54yNMHNtsPEGkTrIKXyW7u7ZyU-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer Developer Toolbar
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Internet Explorer是Windows操作系统中默认捆绑的web浏览器。 Microsoft Internet Explorer的IE8 Developer Toolbar存在漏洞，远程攻击者可利用访问(1)未正确初始化，或(2)已被删除的对象执行任意代码，导致内存被破坏，即"HTML元素内存破坏漏洞"。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-037
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:IE:DEV-TOOLBAR-RCE.html
- https://advisories.checkpoint.com/defense/advisories/public/2012/cpai-12-juno.html/
- https://nvd.nist.gov/vuln/detail/CVE-2012-1874
- http://zone.ci/vulns/ys/310973.html
