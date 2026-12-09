---
title: Beckhoff TwinCAT 操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Beckhoff TwinCAT
published: '2024-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fg6VHUs_r_QLcGD1UhcJ_1JchKwJ6vzqCGmf4FrEoNNdmVwwPBWvHMdx0RilPh_DJv20aXt__xgy-QBD-34roeERibqL1dy9kng
references: []
---

# Beckhoff TwinCAT 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fg6VHUs_r_QLcGD1UhcJ_1JchKwJ6vzqCGmf4FrEoNNdmVwwPBWvHMdx0RilPh_DJv20aXt__xgy-QBD-34roeERibqL1dy9kng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Beckhoff TwinCAT
- **收录日期**：2024-11-02
- **PoC 状态**：Not yet public

## 描述

Beckhoff TwinCAT是德国Beckhoff公司的一套由实时环境和在开发环境中执行控制程序的实时系统组成的软件系统。该系统主要用于PLC（可编程逻辑控制器）编程、诊断和系统配置等。 Beckhoff TwinCAT 1.0.603.0之前版本存在操作系统命令注入漏洞，该漏洞源于具有管理访问权限的本地用户可以在用户界面(UI)上输入特制的设置值，然后执行任意操作系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
