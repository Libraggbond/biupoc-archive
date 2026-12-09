---
title: 泛微E-COLOGY XmlRpcServlet 文件读取漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-COLOGY
published: '2023-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fsEjrJH0RDALDPlzJGDmLtJJZIOZFyEmYU_oDhsHGpRp1Fo1Nxwa62N-CiWTcHLUUxKoPPn-dJBbFcTNtCOq0PxyPXXweDD3dTA
references:
- https://www.ddpoc.com/DVB-2023-5094.html
---

# 泛微E-COLOGY XmlRpcServlet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fsEjrJH0RDALDPlzJGDmLtJJZIOZFyEmYU_oDhsHGpRp1Fo1Nxwa62N-CiWTcHLUUxKoPPn-dJBbFcTNtCOq0PxyPXXweDD3dTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-COLOGY
- **收录日期**：2023-09-08
- **PoC 状态**：Not yet public

## 描述

泛微协同管理应用平台(e-cology)是一套兼具企业信息门户、知识文档管理、工作流程管理、人力资源管理、客户关系管理、项目管理、财务管理、资产管理、供应链管理、数据中心功能的企业大型协同管理平台，并可形成一系列的通用解决方案和行业解决方案。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5094.html
