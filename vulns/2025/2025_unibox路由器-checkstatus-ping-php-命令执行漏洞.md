---
title: Unibox路由器 checkstatus_ping.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: Unibox
published: '2025-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7uBipa39Kv2STd60nVJR6Me2twDTVG18eScodGb2bSG0fbnn7Gqfo6OfsazQh-Ptdz9aKNNefQa_tDTvmOLGWf_3uLMwRUQt52S8BtWcsQ4yZA
references:
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://ddpoc.com/DVB-2025-9133.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/rce/page/5
- https://blog.csdn.net/2303_77176437/article/details/144926789
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://cert.kenet.or.ke/cve-2025-6104-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://sahildhar.github.io/blogpost/Unibox-Controller-Multiple-Remote-Command-Injection-Vulnerabilties/
- https://bdziyi.com/55014/
- https://www.gm7.org/archives/32778
---

# Unibox路由器 checkstatus_ping.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7uBipa39Kv2STd60nVJR6Me2twDTVG18eScodGb2bSG0fbnn7Gqfo6OfsazQh-Ptdz9aKNNefQa_tDTvmOLGWf_3uLMwRUQt52S8BtWcsQ4yZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：Unibox
- **收录日期**：2025-05-06
- **PoC 状态**：Not yet public

## 描述

Wifi-soft UniBox controller 路由器产品中存在一个致命漏洞，/checkstatus_ping.php受命令注入漏洞的影响。未授权的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个路由器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://ddpoc.com/DVB-2025-9133.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/tag/rce/page/5
- https://blog.csdn.net/2303_77176437/article/details/144926789
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://cert.kenet.or.ke/cve-2025-6104-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://sahildhar.github.io/blogpost/Unibox-Controller-Multiple-Remote-Command-Injection-Vulnerabilties/
- https://bdziyi.com/55014/
- https://www.gm7.org/archives/32778
