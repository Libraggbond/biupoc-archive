---
title: 易达科技ECMS /api/data/getData 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 易达科技ECMS
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3syK-11f1kYF9Ow8EGr2vvQ3G1PgmC-LC9d6xYjt__UP9bsq-n9cJ6PCC9FLwDw1GU0SZV9yQ0A5r2UncKZ9FIYQM6ht0js-e0RpWhkt
references:
- https://ddpoc.com/DVB-2026-11228.html
---

# 易达科技ECMS /api/data/getData 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3syK-11f1kYF9Ow8EGr2vvQ3G1PgmC-LC9d6xYjt__UP9bsq-n9cJ6PCC9FLwDw1GU0SZV9yQ0A5r2UncKZ9FIYQM6ht0js-e0RpWhkt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：易达科技ECMS
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

易达科技ECMS是企业内容管理系统，提供文档管理、流程审批、协作办公等功能，广泛应用于政府、金融、教育等行业。易达科技ECMS的 /api/data/getData 接口存在信息泄露漏洞，攻击者可以未经授权获取系统的部门数据，包括部门ID、部门名称、组织架构等敏感信息，可能导致组织架构泄露、内部信息暴露等风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-11228.html
