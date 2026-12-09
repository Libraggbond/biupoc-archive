---
title: 朗速 ERP /Api/DataInterfaceApi.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 朗速ERP
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8I4z1WWyqNURx-xnAzRmqOLoSU5z7XB_boC-Rv1LzMmrhjJLrjzpfo1SPBIjU3vHf_6FZ8B9Tw4KEihgfi2xWi7kn5OCg6YEQ8D2mLEn
references:
- https://www.gm7.org/archives/42941
- https://zone.ci/secarticles/wx/501951.html
- https://www.gm7.org/archives/46076
---

# 朗速 ERP /Api/DataInterfaceApi.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8I4z1WWyqNURx-xnAzRmqOLoSU5z7XB_boC-Rv1LzMmrhjJLrjzpfo1SPBIjU3vHf_6FZ8B9Tw4KEihgfi2xWi7kn5OCg6YEQ8D2mLEn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：朗速ERP
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

朗速ERP是成都朗速科技有限公司开发的一款企业资源计划管理系统，提供生产管理、供应链管理、财务管理、人力资源管理、客户关系管理等核心功能，广泛应用于制造业、商贸流通、工程项目等行业。朗速ERP的 /Api/DataInterfaceApi.ashx 接口存在SQL注入漏洞，攻击者可通过apiNo参数构造恶意SQL语句，利用CONVERT函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/42941
- https://zone.ci/secarticles/wx/501951.html
- https://www.gm7.org/archives/46076
