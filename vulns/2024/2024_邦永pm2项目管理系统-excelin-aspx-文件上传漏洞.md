---
title: 邦永PM2项目管理系统 /ExcelIn.aspx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024
vendor: ''
product: 邦永PM2项目管理系统
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/paVcoxFHwMRW4EQJATSQcRSfV4JuARsnsEqcs3CbSWECZm7ayfuZGWfhb6JWGpfdQOp8VKqGp1nbVqqTktQFrZ5wFHZtPPP3ZtKBc-KZ_RrxAOMwA8rm
references: []
---

# 邦永PM2项目管理系统 /ExcelIn.aspx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/paVcoxFHwMRW4EQJATSQcRSfV4JuARsnsEqcs3CbSWECZm7ayfuZGWfhb6JWGpfdQOp8VKqGp1nbVqqTktQFrZ5wFHZtPPP3ZtKBc-KZ_RrxAOMwA8rm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024
- **影响产品**：邦永PM2项目管理系统
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

邦永公司致力于从事项目管理研究与开发，集项目管理咨询、软件开发、项目管理培训教育为一体的专业外资公司。邦永PM2项目管理系统ExcelIn接口处存在任意文件上传漏洞，未经身份验证的远程攻击者可利用此漏洞上传任意文件，在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
