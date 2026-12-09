---
title: Sickrage电视节目管理系统general-未授权访问后台
cve: ''
severity: 中危
type: 远程命令执行
vendor: ''
product: Sickrage
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1RaEL7PCtanSx9z-eqjnzVU3RwOovrtiyIq4vEtKvt6AYMXspQcZVrFEnjMNFKseFhRDAGAwwK8PpDf1oXLUwXoWi3AiSnD8Z3h1rbCnrUhMssNOc2QDNA
references:
- https://www.ddpoc.com/DVB-2021-1449.html
---

# Sickrage电视节目管理系统general-未授权访问后台

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1RaEL7PCtanSx9z-eqjnzVU3RwOovrtiyIq4vEtKvt6AYMXspQcZVrFEnjMNFKseFhRDAGAwwK8PpDf1oXLUwXoWi3AiSnD8Z3h1rbCnrUhMssNOc2QDNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程命令执行
- **影响产品**：Sickrage
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Sickrage电视节目管理平台 【漏洞描述】该应用在最初安装设置的时候，并未强制要求用户设置用户名和密码。这就导致如果用户不设置登入密码，任何人都可以访问管理页面，并且可以进行一系列设置管理密码等管理员操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1449.html
