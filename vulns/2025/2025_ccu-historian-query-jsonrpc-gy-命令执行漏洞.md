---
title: CCU-Historian /query/jsonrpc.gy 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: CCU-Historian
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AHvoZlmnWeaO3v5bV3alrCeN9eyj87iKHp23XdFRYevXanvH6yOMJtMUx95PrRLC2jfsvCg-ypBp-d5sZjARWUbWYQw4ZD5CRNuL254
references:
- https://github.com/mdzio/ccu-historian
- https://nvd.nist.gov/vuln/detail/CVE-2021-23326
- https://homematic-forum.de/forum/viewtopic.php?t=43360
- https://github.com/mdzio/ccu-historian/wiki
- https://homematic46.rssing.com/chan-77022391/article1459.html
---

# CCU-Historian /query/jsonrpc.gy 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AHvoZlmnWeaO3v5bV3alrCeN9eyj87iKHp23XdFRYevXanvH6yOMJtMUx95PrRLC2jfsvCg-ypBp-d5sZjARWUbWYQw4ZD5CRNuL254) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：CCU-Historian
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

CCU-Historian 是一个开源的档案系统。被用于为eQ-3 的 HomeMatic 家庭自动化系统控制中心 （CCU） 提供长期档案。该系统支持任意代码执行，由于缺乏权限管理，/query/jsonrpc.gy路径可以被直接访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/mdzio/ccu-historian
- https://nvd.nist.gov/vuln/detail/CVE-2021-23326
- https://homematic-forum.de/forum/viewtopic.php?t=43360
- https://github.com/mdzio/ccu-historian/wiki
- https://homematic46.rssing.com/chan-77022391/article1459.html
