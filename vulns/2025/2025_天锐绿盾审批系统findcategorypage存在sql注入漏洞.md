---
title: 天锐绿盾审批系统findCategoryPage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kBf-k0uXwMQtFjfAkBploEFaPGG-QLBcQMcB7NlZMPSDXPjKRnV4cxbA2hcijmqbUX9opYGq4V0VRHfAZDH9aLnI_k4Hq3xLokzdARZX4Si0ZbGqulwbew
references:
- https://mrxn.net/jswz/trwfe-findCategoryPage-sqli.html
- https://ddpoc.com/DVB-2025-10135.html
- https://www.gm7.org/archives/13418
- https://cn-sec.com/archives/4721954.html
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-2
---

# 天锐绿盾审批系统findCategoryPage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kBf-k0uXwMQtFjfAkBploEFaPGG-QLBcQMcB7NlZMPSDXPjKRnV4cxbA2hcijmqbUX9opYGq4V0VRHfAZDH9aLnI_k4Hq3xLokzdARZX4Si0ZbGqulwbew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-09-04
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统findCategoryPage存在SQL注入漏洞。该漏洞允许攻击者通过构造恶意的SQL查询参数，直接操控数据库查询语句，从而获取未授权的数据、修改数据库内容或执行其他恶意操作。这种安全隐患可能导致敏感信息泄露和系统安全性下降。为防止SQL注入攻击，建议对输入数据进行严格的验证和参数化查询，以确保数据库操作的安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findCategoryPage-sqli.html
- https://ddpoc.com/DVB-2025-10135.html
- https://www.gm7.org/archives/13418
- https://cn-sec.com/archives/4721954.html
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-2
