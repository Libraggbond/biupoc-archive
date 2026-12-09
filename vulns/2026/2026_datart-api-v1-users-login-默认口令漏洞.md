---
title: Datart /api/v1/users/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: datart
product: Datart
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/w9flqSSnoLOlJZ7eMuhb5L5XZ3UcIa9w3cNchWegyP4b5_DWys9TKm3B7mIYih0Xvk7jqu6QwUBcpkwUC_yiag3zx8bIWtXB
references:
- https://running-elephant.github.io/datart-docs/docs/
- https://hub.docker.com/r/datart/datart
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://www.yingjikeji.cn/sys-nd/701.html
- https://www.knowsafe.com/ti/info/0/1000499
---

# Datart /api/v1/users/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w9flqSSnoLOlJZ7eMuhb5L5XZ3UcIa9w3cNchWegyP4b5_DWys9TKm3B7mIYih0Xvk7jqu6QwUBcpkwUC_yiag3zx8bIWtXB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Datart
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

Datart 是一款开源的数据可视化与商业智能分析平台，提供数据源管理、数据集建模、仪表盘、图表分析、权限管理等功能，广泛应用于企业数据分析和报表展示场景。Datart /api/v1/users/login 接口存在默认口令漏洞，攻击者可使用默认凭据登录系统并获取访问令牌。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://running-elephant.github.io/datart-docs/docs/
- https://hub.docker.com/r/datart/datart
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://www.yingjikeji.cn/sys-nd/701.html
- https://www.knowsafe.com/ti/info/0/1000499
