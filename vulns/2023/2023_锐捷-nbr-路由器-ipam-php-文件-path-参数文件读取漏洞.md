---
title: 锐捷 NBR 路由器 ipam.php 文件 path 参数文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: 锐捷
product: 锐捷NBR路由器
published: '2023-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c-6-GDh7pWUDpI6zYGVYjghsJUUZj3CZtddqAWTPQQ0M1_CfhNKpY0Hehj00yi0Nbzvcp6LtFMjz86bQTz47ZBTkhykeWCNZZAXIh5yb533EmPz8TFgKpDGE
references:
- https://gobysec.net/updates#Ruijie
---

# 锐捷 NBR 路由器 ipam.php 文件 path 参数文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c-6-GDh7pWUDpI6zYGVYjghsJUUZj3CZtddqAWTPQQ0M1_CfhNKpY0Hehj00yi0Nbzvcp6LtFMjz86bQTz47ZBTkhykeWCNZZAXIh5yb533EmPz8TFgKpDGE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：锐捷NBR路由器
- **收录日期**：2023-10-19
- **PoC 状态**：Not yet public

## 描述

锐捷 NBR 路由器是一款锐捷网络旗下的路由器。锐捷 NBR 路由器 ipam.php 文件 path 参数存在文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Ruijie
