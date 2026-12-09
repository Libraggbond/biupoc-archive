---
title: 浙大恩特客户资源管理系统-purchaseaction-entphone-sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_vV6VppNY6bR-gJok4Mn5KP6g-rCrdk4NqoPwbdw7XvkzOlIazqRxXw3jZ3ewA4kSrDlGmzJwa5I8uso4CDh2hmItsawRntN20RxXwOZErwwOLWqRwY0e35q7mkimoi4cg
references:
- https://www.ddpoc.com/DVB-2024-6185.html
---

# 浙大恩特客户资源管理系统-purchaseaction-entphone-sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_vV6VppNY6bR-gJok4Mn5KP6g-rCrdk4NqoPwbdw7XvkzOlIazqRxXw3jZ3ewA4kSrDlGmzJwa5I8uso4CDh2hmItsawRntN20RxXwOZErwwOLWqRwY0e35q7mkimoi4cg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统 purchaseaction接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句，成功注入并执行恶意数据库操作，可能导致敏感信息泄露、数据库被篡改或其他严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6185.html
