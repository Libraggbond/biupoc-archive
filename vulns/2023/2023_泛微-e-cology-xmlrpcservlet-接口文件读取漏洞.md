---
title: 泛微 e-cology XmlRpcServlet 接口文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 泛微
product: 泛微e-cology
published: '2023-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RA41dY66XO1xDe2lcYhoVtCZ3liYBcO7Vj4m5feNYK0qS7kPR4FsbFbWrVzYNEUuBOXbmKptjSfMb5UPJGekBB5VU9C8k7wgmQ5Rv5l40_iU
references:
- https://gobysec.net/updates#Weaver
---

# 泛微 e-cology XmlRpcServlet 接口文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RA41dY66XO1xDe2lcYhoVtCZ3liYBcO7Vj4m5feNYK0qS7kPR4FsbFbWrVzYNEUuBOXbmKptjSfMb5UPJGekBB5VU9C8k7wgmQ5Rv5l40_iU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：泛微e-cology
- **收录日期**：2023-09-07
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是专为大中型企业制作的OA办公系统,支持PC端、移动端和微信端同时办公等。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
