---
title: Deluge /json 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Deluge
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qkOna1gXbKPatCGzo7NTKHnbxv2qTIQdgxjZYa3kv4H9Yu8GiBgxCGC9s5w_wZZula_Ma20fIAJZiw
references:
- https://securitylab.github.com/advisories/GHSL-2024-188_GHSL-2024-191_Deluge/
- https://deluge.readthedocs.io/en/latest/
- https://github.com/deluge-torrent/deluge
---

# Deluge /json 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qkOna1gXbKPatCGzo7NTKHnbxv2qTIQdgxjZYa3kv4H9Yu8GiBgxCGC9s5w_wZZula_Ma20fIAJZiw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Deluge
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

Deluge 是一款免费的开源 BitTorrent 客户端，适用于多种作系统，采用守护进程/客户端模型 。它轻量且高度可配置，依赖插件来增加核心之外的大部分功能。Deluge 存在默认口令 deluge。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://securitylab.github.com/advisories/GHSL-2024-188_GHSL-2024-191_Deluge/
- https://deluge.readthedocs.io/en/latest/
- https://github.com/deluge-torrent/deluge
