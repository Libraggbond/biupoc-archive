---
title: Casdoor static 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: Casdoor
published: '2023-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VpxBHy6Lq-0yevoxGSWI90JyotDe3VELsDYp9eA1wTM0vNAceKpr2yBTh9F1IX2ajOPJFhW5g5QrN7VRAHGkTanU
references:
- https://www.ddpoc.com/DVB-2023-5198.html
---

# Casdoor static 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VpxBHy6Lq-0yevoxGSWI90JyotDe3VELsDYp9eA1wTM0vNAceKpr2yBTh9F1IX2ajOPJFhW5g5QrN7VRAHGkTanU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Casdoor
- **收录日期**：2023-10-05
- **PoC 状态**：Not yet public

## 描述

Casdoor 是一个基于 OAuth 2.0 / OIDC 的 UI 优先集中认证 / 单点登录 (SSO) 平台。Casdoor static存在任意文件读取漏洞，攻击者通过发送特殊的请求包可以获取服务器中的敏感文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5198.html
