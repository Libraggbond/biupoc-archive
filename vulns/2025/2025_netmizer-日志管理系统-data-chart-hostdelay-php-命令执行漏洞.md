---
title: NetMizer 日志管理系统 /data/chart/hostdelay.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: NetMizer
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P4eSaaz_cpCNPzV741yn8AjroyVsitOqSDWLAuwB9G-sut_HW_EoyK5j1YrlmLerqGDuIUdsvZYfGKYVeTAZGsegLMEXwDAjfX335BPLxx68RMMszZco-fi5RGIUlCrkwHiD
references:
- https://mrxn.net/jswz/netmizer-data-chart-hostdelay-username-rce.html
- https://cn-sec.com/archives/3957219.html
- https://www.ddpoc.com/DVB-2024-6153.html
- https://www.ctfiot.com/195667.html
- https://mrxn.net/jswz/netmizer-data-search-position-nodeid-rce.html
- https://blog.csdn.net/2301_81383433/article/details/146515867
---

# NetMizer 日志管理系统 /data/chart/hostdelay.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P4eSaaz_cpCNPzV741yn8AjroyVsitOqSDWLAuwB9G-sut_HW_EoyK5j1YrlmLerqGDuIUdsvZYfGKYVeTAZGsegLMEXwDAjfX335BPLxx68RMMszZco-fi5RGIUlCrkwHiD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：NetMizer
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统存在命令执行漏洞，攻击者可以通过在/data/chart/hostdelay.php接口的username参数中注入恶意命令，从而在服务器上执行任意命令，可能导致敏感信息泄露或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-data-chart-hostdelay-username-rce.html
- https://cn-sec.com/archives/3957219.html
- https://www.ddpoc.com/DVB-2024-6153.html
- https://www.ctfiot.com/195667.html
- https://mrxn.net/jswz/netmizer-data-search-position-nodeid-rce.html
- https://blog.csdn.net/2301_81383433/article/details/146515867
