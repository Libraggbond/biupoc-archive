---
title: Hessian HessianServlet Resin链 反序列化RCE漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Resin
published: '2024-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ffk9n4STa3DbUCaIaR2aDzbtSW03g9MePhvS5QN1I89uOs-XNfVvuE-Bxw--OHcFDeQgzBeJBHA0KeDCZH-PYH4svfNyidKJTjA
references:
- https://www.ddpoc.com/DVB-2024-6977.html
---

# Hessian HessianServlet Resin链 反序列化RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ffk9n4STa3DbUCaIaR2aDzbtSW03g9MePhvS5QN1I89uOs-XNfVvuE-Bxw--OHcFDeQgzBeJBHA0KeDCZH-PYH4svfNyidKJTjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Resin
- **收录日期**：2024-04-29
- **PoC 状态**：Not yet public

## 描述

Hessian是一个轻量级的RPC框架。它基于HTTP协议传输，使用Hessian二进制序列化，对于数据包比较大的情况比较友好。 Hessian 4.0.60HessianServlet 配置不当导致存在命令执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6977.html
