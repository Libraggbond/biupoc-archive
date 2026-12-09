---
title: 宏景eHR /servlet/OutputCode 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 宏景
product: 宏景eHR
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6nwaaCCMJpWQ3RDuumEZ-jfUuxrquUMj5_exFGKrD4ClscEVCFiB09IRhJSv0Bz3AgsEt-RrB1wtzq8m4B8K2HgZ-2f6Csc_RzFf
references: []
---

# 宏景eHR /servlet/OutputCode 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6nwaaCCMJpWQ3RDuumEZ-jfUuxrquUMj5_exFGKrD4ClscEVCFiB09IRhJSv0Bz3AgsEt-RrB1wtzq8m4B8K2HgZ-2f6Csc_RzFf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：宏景eHR
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

宏景eHR OutputCode接口处存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件(如数据库配置文件、系统配置文件)、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
