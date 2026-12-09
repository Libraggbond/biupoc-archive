---
title: Jeeplus快速开发平台 resetPassword SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: jeeplus
product: JeePlus
published: '2024-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OdhdDEpZE8sWsFu523Ma-1e79Rgkw3r_PdWLUP9XjzcmNb3u5OuRE2_TENQ5XZ-IlZuqvkM1bXODMtrbO5nrIx25ilMjqpRORvIZd8vcC2oLXg
references:
- https://www.ddpoc.com/DVB-2024-6137.html
---

# Jeeplus快速开发平台 resetPassword SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OdhdDEpZE8sWsFu523Ma-1e79Rgkw3r_PdWLUP9XjzcmNb3u5OuRE2_TENQ5XZ-IlZuqvkM1bXODMtrbO5nrIx25ilMjqpRORvIZd8vcC2oLXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：JeePlus
- **收录日期**：2024-02-06
- **PoC 状态**：Not yet public

## 描述

Jeeplus快速开发平台 resetPassword 接口存在SQL注入漏洞，未经授权的攻击者可利用此漏洞获取数据库权限，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6137.html
