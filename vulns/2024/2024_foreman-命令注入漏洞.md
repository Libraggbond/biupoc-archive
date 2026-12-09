---
title: Foreman 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Foreman
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ry-8NePAoQ5QlOMIhcSnE772TIIeQ5QSD2Zju5PtAOxYHClHWrN1HX20IOFQc7oF5phyiUo
references: []
---

# Foreman 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ry-8NePAoQ5QlOMIhcSnE772TIIeQ5QSD2Zju5PtAOxYHClHWrN1HX20IOFQc7oF5phyiUo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Foreman
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

Foreman是Foreman开源的一套用于物理和虚拟服务器中的生命周期管理工具。该工具提供服务开通、配置管理以及报告状态等功能。 Foreman存在命令注入漏洞，该漏洞源于通过“Host Init Config”页面上的“Install Packages”字段发现了命令注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
