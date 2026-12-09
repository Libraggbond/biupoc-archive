---
title: 明源云ERP /GetErpConfig.aspx 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: 明源云
product: 明源云ERP
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qXiK2ekLWqB1WLsUle6dFZiBJNXu3R-gFWmP1UaVEicX3Vb7lLKaDPwQW6xxjXGMZLJllsONhiyA5ZpdSNzKIR63ZgALfoMOAIVVfBA
references: []
---

# 明源云ERP /GetErpConfig.aspx 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qXiK2ekLWqB1WLsUle6dFZiBJNXu3R-gFWmP1UaVEicX3Vb7lLKaDPwQW6xxjXGMZLJllsONhiyA5ZpdSNzKIR63ZgALfoMOAIVVfBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：明源云ERP
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

明源云ERP报表服务依托于明源云ERP系统的强大功能，通过数据采集、数据分析、报表生成和数据可视化等功能，帮助企业实现数据的全面管理和深入分析。该服务支持多种自定义报表和图表类型，满足企业不同的数据管理需求。&nbsp;明源云ERP报表服务 GetErpConfig.aspx 接口存在信息泄露漏洞，未经身份验证的远程攻击者可利用此漏洞获取内部数据库敏感配置信息，导致系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
