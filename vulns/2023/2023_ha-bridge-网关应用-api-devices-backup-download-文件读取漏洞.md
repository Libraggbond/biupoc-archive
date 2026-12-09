---
title: HA-Bridge 网关应用 /api/devices/backup/download 文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: HA-Bridge
published: '2023-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fjzc4wjUERMfsZYTAPH9fsOeZ8AVGBghApRXS1x9ClGH-ObaFiowbzw6R_iZPW4g1zguPC2JAVJj5p0WOMMaX3qj4y5F1yCFKQscpAGwkmpw8M7fwC2fPjXwdSRFUcJMrg
references:
- https://www.ddpoc.com/DVB-2023-5049.html
---

# HA-Bridge 网关应用 /api/devices/backup/download 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fjzc4wjUERMfsZYTAPH9fsOeZ8AVGBghApRXS1x9ClGH-ObaFiowbzw6R_iZPW4g1zguPC2JAVJj5p0WOMMaX3qj4y5F1yCFKQscpAGwkmpw8M7fwC2fPjXwdSRFUcJMrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：HA-Bridge
- **收录日期**：2023-09-04
- **PoC 状态**：Not yet public

## 描述

HA Bridge是家庭自动化桥，模拟 Philips Hue 灯光系统，可以控制其他系统，例如 Vera、Harmony Hub、Nest、MiLight灯泡或具有 http/https/tcp/udp 接口的任何其他系统。攻击者可通过该漏洞读取系统重要文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5049.html
