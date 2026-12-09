---
title: 泛微e-cology /cpt/capital/CptInstock1Ajax.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微e-cology
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XyLAnXkIGBGyeBvUBuZYy1kPPvsR5InIDKqQbp2deYUc499wpaKClKeCG0Ej5vy2T75xQMWTtqs5it20flIB7t52mZoIVCijEVOmlXzTaXJNia6pFq3tftepTg
references: []
---

# 泛微e-cology /cpt/capital/CptInstock1Ajax.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XyLAnXkIGBGyeBvUBuZYy1kPPvsR5InIDKqQbp2deYUc499wpaKClKeCG0Ej5vy2T75xQMWTtqs5it20flIB7t52mZoIVCijEVOmlXzTaXJNia6pFq3tftepTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

&nbsp;泛微协同管理应用平台e-cology是一套兼具企业信息门户、知识文档管理、工作流程管理、人力资源管理、客户关系管理、项目管理、财务管理、资产管理、供应链管理、数据中心功能的企业大型协同管理平台。&nbsp;泛微协同管理应用平台e-cology&nbsp;/cpt/capital/CptInstock1Ajax.jsp&nbsp;接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
