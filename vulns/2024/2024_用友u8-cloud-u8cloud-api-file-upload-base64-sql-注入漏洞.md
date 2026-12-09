---
title: 用友U8 Cloud /u8cloud/api/file/upload/base64 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Tctp4lm1F6ETEZNM59VF2ghPj0il1Wkwuvc1JvvUEVYYMz1SyMqX4h3gWZHmwP90gaFJf41VMpIB1ciI07BpwZ4DBJQSjx_jTr_C16aMwgyyS3YTvk
references:
- https://gobysec.net/updates#UFIDA
---

# 用友U8 Cloud /u8cloud/api/file/upload/base64 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Tctp4lm1F6ETEZNM59VF2ghPj0il1Wkwuvc1JvvUEVYYMz1SyMqX4h3gWZHmwP90gaFJf41VMpIB1ciI07BpwZ4DBJQSjx_jTr_C16aMwgyyS3YTvk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

用友U8C-Cloud是一款由用友软件开发的企业级管理软件，也被称为用友U8C。它是用友公司的核心产品之一，旨在帮助企业实现全面的信息化管理和运营。用友-U8C-Cloud提供了一系列功能模块，涵盖了企业资源规划（ERP）、财务会计、人力资源管理、供应链管理、生产制造、销售与客户关系管理等方面。它可以帮助企业集中管理和控制各个业务流程，提高工作效率、降低成本，并提供决策支持和业务分析等功能。用友U8C-loud /u8cloud/api/file/upload/base64接口存在SQL注入漏洞，攻击者可以利用该漏洞执行任意SQL语句，如查询数据、下载数据、写入webshell、执行系统命令以及绕过登录限制等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#UFIDA
