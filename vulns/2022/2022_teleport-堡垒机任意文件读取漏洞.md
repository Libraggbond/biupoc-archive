---
title: Teleport 堡垒机任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Teleport
published: '2022-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CBF32Unao_KAKosJsSOErgFDx0IOZAh-uE-W2Vr0DUT9BP4er_Uih0l11QrnOsF0icFIaznOl-AbU1WWp0ezD30wmyKk
references: []
---

# Teleport 堡垒机任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CBF32Unao_KAKosJsSOErgFDx0IOZAh-uE-W2Vr0DUT9BP4er_Uih0l11QrnOsF0icFIaznOl-AbU1WWp0ezD30wmyKk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Teleport
- **收录日期**：2022-12-14
- **PoC 状态**：Not yet public

## 描述

Teleport是一款简单易用的堡垒机系统，具有小巧、易用、易于集成的特点，支持RDP和SSH协议的跳转和管理。teleport堡垒机在处理获取文件内容过程中直接拼接了参数到文件路径中导致任意文件读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
