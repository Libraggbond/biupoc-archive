---
title: 宏景eHR /templates/attestation/../../general/muster/hmuster/openFile.jsp 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 宏景
product: 宏景eHR
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m1eLItEUUAgbk5ieQJJuk4yL6-u-sOGOPWD4R9u1aYLdFFCbgBnRyRxtlV5hlDBZKcIKxu24RpVcKZJXTqp-5HiDNtLSGeyjbawUBE1bukMSXPp3vk_xtHzbEJi-4NdREs490S5z3IhGKseT318
references:
- https://gobysec.net/updates#Hongjing
---

# 宏景eHR /templates/attestation/../../general/muster/hmuster/openFile.jsp 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m1eLItEUUAgbk5ieQJJuk4yL6-u-sOGOPWD4R9u1aYLdFFCbgBnRyRxtlV5hlDBZKcIKxu24RpVcKZJXTqp-5HiDNtLSGeyjbawUBE1bukMSXPp3vk_xtHzbEJi-4NdREs490S5z3IhGKseT318) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：宏景eHR
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

宏景eHR人力资源管理软件是一款人力资源管理与数字化应用相融合，满足动态化、协同化、流程化、战略化需求的软件。宏景eHR openFile.jsp 接口处存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Hongjing
