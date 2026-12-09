---
title: 网康 NS-ASG check_VirtualSiteId SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 网康
product: 网康NS-ASG
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6VnW8CEps--AKMS6cxtdRIZE-nj80-cViUrUFX2Epgk8KnI1_7T4uAJqqDYLsaD8xC8gqm8893yNLkFgEZqX7yDhjbrxzTgqmYI3bQ
references:
- https://avd.aliyun.com/detail?id=AVD-2023-7161
- http://cn-sec.com/archives/2371071.html
- https://vuldb.com/?id=249183
- https://vuldb.com/vuln/257284
- https://github.com/fixitc/cve/blob/main/sql.md
- https://github.com/flyyue2001/cve/blob/main/NS-ASG-index.php-check-VirtualSiteId-sql.md
---

# 网康 NS-ASG check_VirtualSiteId SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6VnW8CEps--AKMS6cxtdRIZE-nj80-cViUrUFX2Epgk8KnI1_7T4uAJqqDYLsaD8xC8gqm8893yNLkFgEZqX7yDhjbrxzTgqmYI3bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：网康NS-ASG
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

网康 NS-ASG是一款软硬件一体化的应用安全接入产品。网康 NS-ASG存在sql注入漏洞，该漏洞是由于应用对用户请求的check_virtualsiteID参数的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-7161
- http://cn-sec.com/archives/2371071.html
- https://vuldb.com/?id=249183
- https://vuldb.com/vuln/257284
- https://github.com/fixitc/cve/blob/main/sql.md
- https://github.com/flyyue2001/cve/blob/main/NS-ASG-index.php-check-VirtualSiteId-sql.md
