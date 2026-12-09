---
title: WireGuard UI /login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: WireGuard UI
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/URLm2iDjOtpjCQJAcRsJTJg1An4xb-PpHOWZHsN1ppdYe3gyTGnEhbOkzD-oTUQJPzN-hh_mD9bfdDzW-Jm1a60
references:
- https://stack.chaitin.com/poc/detail/5035
- https://github.com/ngoduykhanh/wireguard-ui/blob/master/README.md
- https://github.com/ngoduykhanh/wireguard-ui/issues/97
- https://github.com/ngoduykhanh/wireguard-ui
- https://hostkey.com/documentation/marketplace/security/wireguard/
---

# WireGuard UI /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/URLm2iDjOtpjCQJAcRsJTJg1An4xb-PpHOWZHsN1ppdYe3gyTGnEhbOkzD-oTUQJPzN-hh_mD9bfdDzW-Jm1a60) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：WireGuard UI
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

WireGuard-UI&nbsp;是一个基于 Web 的用户界面，用于管理和配置 WireGuard VPN。WireGuard 是一个现代化、快速且安全的 VPN 协议，而 WireGuard-UI 则为用户提供了一个直观的图形界面，以简化配置和管理过程&nbsp;&nbsp;&nbsp;WireGuard-UI&nbsp;存在默认⼝令，攻击者可利⽤默认⼝令&nbsp;admin/admin&nbsp;登录系统后台，查看WireGuard用户端的用户信息，如用户名，用户邮箱，IP分配等，同时可查看WireGuard服务器端的信息，如接口地址，监听端口等相关参数

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/poc/detail/5035
- https://github.com/ngoduykhanh/wireguard-ui/blob/master/README.md
- https://github.com/ngoduykhanh/wireguard-ui/issues/97
- https://github.com/ngoduykhanh/wireguard-ui
- https://hostkey.com/documentation/marketplace/security/wireguard/
