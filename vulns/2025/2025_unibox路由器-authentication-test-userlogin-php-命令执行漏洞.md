---
title: Unibox路由器 authentication/test_userlogin.php 命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Unibox
published: '2025-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_SEl9wctI9VefsKSL6QV5QNRgtJWwUmTG8qo2Hxx0DGK5B9QVLtgR_FUAsbN4lbBjB9G-Fo1FmF8aKtAYVyE4cQZ775ulyFXF6XkawmPBLvmDFDnMhtGvGL-jVuJLOU
references:
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://ddpoc.com/DVB-2025-9135.html
- https://wiki.shikangsi.com/list/wiki/?page=5
- https://cn.t00ls.com/articles-73321.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/rce/page/5
- https://cert.kenet.or.ke/cve-2025-6103-wifi-soft-unibox-controller-os-command-injection-vulnerability
---

# Unibox路由器 authentication/test_userlogin.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_SEl9wctI9VefsKSL6QV5QNRgtJWwUmTG8qo2Hxx0DGK5B9QVLtgR_FUAsbN4lbBjB9G-Fo1FmF8aKtAYVyE4cQZ775ulyFXF6XkawmPBLvmDFDnMhtGvGL-jVuJLOU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Unibox
- **收录日期**：2025-05-06
- **PoC 状态**：Not yet public

## 描述

Wifi-soft UniBox controller 路由器产品中存在一个致命漏洞，/authentication/test_userlogin.php受命令注入漏洞的影响。未授权的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个路由器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://ddpoc.com/DVB-2025-9135.html
- https://wiki.shikangsi.com/list/wiki/?page=5
- https://cn.t00ls.com/articles-73321.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/rce/page/5
- https://cert.kenet.or.ke/cve-2025-6103-wifi-soft-unibox-controller-os-command-injection-vulnerability
