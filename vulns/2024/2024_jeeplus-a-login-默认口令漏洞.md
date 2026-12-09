---
title: Jeeplus /a/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令,两高一弱
vendor: jeeplus
product: Jeeplus
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gv4VXLr_WhiPRsgaQrGkrLqFTTcz8dqsPQR1FRvMm218EKl_SsWuNonQveHUqvX0M1ewPmqiUDT5aXo-Cok
references:
- https://gobysec.net/updates#Jeeplus
---

# Jeeplus /a/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gv4VXLr_WhiPRsgaQrGkrLqFTTcz8dqsPQR1FRvMm218EKl_SsWuNonQveHUqvX0M1ewPmqiUDT5aXo-Cok) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令,两高一弱
- **影响产品**：Jeeplus
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

JeePlus是一个软件快速开发平台，使用多种现代Web技术，包括Spring Cloud/Spring Boot、MyBatis Plus、Spring Security、Redis、Vue3、Element Plus等。该平台支持多种数据库，如MySQL、Oracle、sqlserver、postgresql等。JeePlus采用标准的SOA架构，依托优秀的前台富客户端框架实现展示层的MVC（Model View Controller）再分层。未授权的攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能，从而对系统造成危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Jeeplus
