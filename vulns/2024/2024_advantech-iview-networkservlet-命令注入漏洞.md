---
title: Advantech iView NetworkServlet 命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: Advantech iView NetworkServlet
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aKFYHfIrko8cqQtgLZeQj609wx1bKiNoE784X_Thp4ruG9j6OZoSHH9KbyorYls_oPtZqG4LMtSe2B3iZm6xQIoT8HDP1zjgppIAcQ
references: []
---

# Advantech iView NetworkServlet 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aKFYHfIrko8cqQtgLZeQj609wx1bKiNoE784X_Thp4ruG9j6OZoSHH9KbyorYls_oPtZqG4LMtSe2B3iZm6xQIoT8HDP1zjgppIAcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：Advantech iView NetworkServlet
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Advantech iView 存在一个命令注入漏洞。此漏洞是由于应用程序在更新 NetworkServlet 数据库时对 backup_filename 参数的输入验证不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
