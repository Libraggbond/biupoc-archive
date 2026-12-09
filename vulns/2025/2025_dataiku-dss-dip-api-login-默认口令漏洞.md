---
title: Dataiku DSS /dip/api/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Dataiku DSS
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TtlJxXpoYTD2pMXE4x81OrZNAOhJj-ZBvQhn4zk8pJ2O5NOuxuh82mhfoHVOIJRliPHCb2bK-d6ADYjYi2_An3hGVry0z8AI
references:
- https://s4e.io/tools/dataiku-data-science-studio-default-login-scanner
- https://doc.dataiku.com/dss/latest/security/index.html
- https://doc.dataiku.com/dss/latest/security/passwords-security.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-51717
- https://doc.dataiku.com/dss/latest/security/advanced-options.html
---

# Dataiku DSS /dip/api/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TtlJxXpoYTD2pMXE4x81OrZNAOhJj-ZBvQhn4zk8pJ2O5NOuxuh82mhfoHVOIJRliPHCb2bK-d6ADYjYi2_An3hGVry0z8AI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Dataiku DSS
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

Dataiku DSS 是一个协作式数据科学平台，集成了数据准备、机器学习和部署，面向数据专业团队 。它提供了一个用户友好的界面，帮助用户通过连接各种数据源、准备数据和创建模型来构建和部署预测应用。该平台支持数据分析、可视化和人工智能驱动的应用，旨在实现数据科学家、工程师和分析师等不同角色之间的高效协作。Dataiku DSS存在默认管理账户admin/admin。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://s4e.io/tools/dataiku-data-science-studio-default-login-scanner
- https://doc.dataiku.com/dss/latest/security/index.html
- https://doc.dataiku.com/dss/latest/security/passwords-security.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-51717
- https://doc.dataiku.com/dss/latest/security/advanced-options.html
