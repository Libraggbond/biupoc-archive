---
title: 科立讯通信指挥调度管理平台 /app/ext/ajax_users.php 文件 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 科立讯通信指挥调度管理平台
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/junVgGvJhYtA2ep2FefzjhhSZoazR1LS1T-3a6tiXzg1Q_nLEgasmPxFLSUsN9KBq7ivwPGkraVezhru6yAXPwsKzoHFbuVzoDHnc--5DEKndR0mji8rKMwtnj02TXWOXpqPIhAGeLVI4gIrXAvqkpaG
references:
- https://gobysec.net/updates#kirisun
---

# 科立讯通信指挥调度管理平台 /app/ext/ajax_users.php 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/junVgGvJhYtA2ep2FefzjhhSZoazR1LS1T-3a6tiXzg1Q_nLEgasmPxFLSUsN9KBq7ivwPGkraVezhru6yAXPwsKzoHFbuVzoDHnc--5DEKndR0mji8rKMwtnj02TXWOXpqPIhAGeLVI4gIrXAvqkpaG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：科立讯通信指挥调度管理平台
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是一个专门针对通信行业的管理平台。该产品旨在提供高效的Q 指挥调度和管理解决方案，以帮助通信运营商或相关机构实现更好的运营效率和服务质量。该平台提供强大的指挥调度功能，可以实时监控和管理通信网络设备、维护人员和工作任务等。用户可以通过该平台发送指令、调度人员、分配任务，并即时获取现场反馈和报告。福建科立讯通信指挥调度管理平台 aiax users.php接囗处存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#kirisun
