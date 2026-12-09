---
title: 泛微E-Cology CptInstock1Ajax接口 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Cology
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C3e3KNwqNs7dhsC-8v_ES5kqYsAqHSm77qTtde8a5sj3bw3Il-DCv2J2oKW2NiKLZmYkhjA0St4P8BKddc9RLlL-wPifRy2nMcM0h-XooA
references: []
---

# 泛微E-Cology CptInstock1Ajax接口 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3e3KNwqNs7dhsC-8v_ES5kqYsAqHSm77qTtde8a5sj3bw3Il-DCv2J2oKW2NiKLZmYkhjA0St4P8BKddc9RLlL-wPifRy2nMcM0h-XooA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Cology
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是一套兼具企业信息门户、知识文档管理、工作流程管理、人力资源管理、客户关系管理、项目管理、财务管理、资产管理、供应链管理、数据中心功能的企业大型协同管理平台。 该漏洞存在于泛微e-cology的/cpt/capital/CptInstock1Ajax.jsp接口，id参数并未在安全规则中限制，从而导致SQL注入漏洞。攻击者可利用该漏洞获取数据库敏感信息以及服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
