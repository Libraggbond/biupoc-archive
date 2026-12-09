---
title: NetMizer流量管理系统 connect.php 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: NetMizer流量管理系统
published: '2025-05-07 16:22:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BgdZEenaJ0Gknegv2dMCKV_F9Y-SIu2dMmCcX9qAYOsvZkiJU1KubfLbSQcBmKPKtllQ7lGa6JRE6Iieb822KZcBcR64GqugQZsucK1VKfQGD6si
references:
- https://mrxn.net/jswz/netmizer-manage-connect-start-ifname-rce.html
- https://cn-sec.com/archives/3972780.html
- https://mrxn.net/record/202504
- https://mrxn.net/tag/rce/page/5
---

# NetMizer流量管理系统 connect.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BgdZEenaJ0Gknegv2dMCKV_F9Y-SIu2dMmCcX9qAYOsvZkiJU1KubfLbSQcBmKPKtllQ7lGa6JRE6Iieb822KZcBcR64GqugQZsucK1VKfQGD6si) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：NetMizer流量管理系统
- **收录日期**：2025-05-07 16:22:23
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-manage-connect-start-ifname-rce.html
- https://cn-sec.com/archives/3972780.html
- https://mrxn.net/record/202504
- https://mrxn.net/tag/rce/page/5
