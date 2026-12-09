---
title: smanga漫画阅读系统远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: lkw199711
product: Smanga
published: '2023-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wCWX2SpBC01gsYVadOE5dj75R-Mz-SMfOVZ8Dmv6f4QL5AZuGyfMZB6YwMLTtRaB3YSo-CnTJa9KIuzVOMdz-MSqTQA2NJwFRlsR
references:
- https://www.ddpoc.com/DVB-2023-5079.html
---

# smanga漫画阅读系统远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wCWX2SpBC01gsYVadOE5dj75R-Mz-SMfOVZ8Dmv6f4QL5AZuGyfMZB6YwMLTtRaB3YSo-CnTJa9KIuzVOMdz-MSqTQA2NJwFRlsR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Smanga
- **收录日期**：2023-09-07
- **PoC 状态**：Not yet public

## 描述

smanga是一个漫画流媒体阅读应用。以embyplex为灵感，为解决漫画阅读需求而开发的漫画阅读器。其中/php/manga/delete.php接口处存在未授权远程代码执行漏洞，攻击者可在目标主机执行任意命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5079.html
