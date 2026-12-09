---
title: 华望云会议管理平台syslog.inc存在后台SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 华望云会议管理平台
published: '2024-09-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jk_YhmXMByc-CC7lF-uB7AQUldvlFcNQTO3EhBxEqwEJm602x7UkTavDZ94oaC-ihur0fF3YOBA_XDMD7Qc_NXqcVP4QZTV47l3XkCvWDMR7PHVvnGmW8wxLKA
references: []
---

# 华望云会议管理平台syslog.inc存在后台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jk_YhmXMByc-CC7lF-uB7AQUldvlFcNQTO3EhBxEqwEJm602x7UkTavDZ94oaC-ihur0fF3YOBA_XDMD7Qc_NXqcVP4QZTV47l3XkCvWDMR7PHVvnGmW8wxLKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：华望云会议管理平台
- **收录日期**：2024-09-14
- **PoC 状态**：Not yet public

## 描述

华望云会议管理平台 syslog.inc 接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
