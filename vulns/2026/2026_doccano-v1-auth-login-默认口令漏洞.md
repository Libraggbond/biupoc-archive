---
title: Doccano /v1/auth/login/ 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: doccano
product: Doccano
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AA-1RwbW9sW7ITMYwfm-dD8_WeO8rjuuR6uqmkMiav8GzhOik3InGXG9XYejyEFDu258E0p3UKALJCEc9MHzS_n_ARuW
references:
- https://doccano.github.io/doccano/
- https://github.com/doccano/doccano/issues/1130
- https://github.com/doccano/doccano/issues/1084
- https://github.com/doccano/doccano/issues/836
- https://github.com/doccano/doccano/issues/857
- https://doccano.github.io/doccano/faq/
---

# Doccano /v1/auth/login/ 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AA-1RwbW9sW7ITMYwfm-dD8_WeO8rjuuR6uqmkMiav8GzhOik3InGXG9XYejyEFDu258E0p3UKALJCEc9MHzS_n_ARuW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Doccano
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

Doccano是一个开源的文本标注平台，由Heritage Initiative开发，是数据科学团队进行自然语言处理（NLP）任务标注的核心工具。该产品采用Django+Vue.js技术架构，涵盖文本分类、序列标注、序列到序列标注等核心功能模块，支持多用户协作、项目管理和数据导出等复杂业务场景，广泛应用于机器学习、人工智能、数据挖掘等国民经济重点行业。Doccano的 /v1/auth-token 接口存在默认口令漏洞，系统使用预设的管理员凭据（admin:password），攻击者可以直接利用这些默认凭据登录系统，获取完整的管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://doccano.github.io/doccano/
- https://github.com/doccano/doccano/issues/1130
- https://github.com/doccano/doccano/issues/1084
- https://github.com/doccano/doccano/issues/836
- https://github.com/doccano/doccano/issues/857
- https://doccano.github.io/doccano/faq/
