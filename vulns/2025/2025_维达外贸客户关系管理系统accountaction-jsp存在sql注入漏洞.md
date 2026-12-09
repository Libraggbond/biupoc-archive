---
title: 维达外贸客户关系管理系统AccountAction.jsp存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 维达外贸客户关系管理系统
published: '2025-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UX7rzZh0yGZTL527UNx5tRYla28zrYADaHtcsyz1PMAwqGaX2YQih9Fx__5gkeOG4Acg58XKuCQ6VGcr6aMqzryG8XdCzQzpepNMOIz1h3iiXeQqP_8DMK43V4Tp3LQrsVtmh-4
references:
- https://ddpoc.com/DVB-2025-10308.html
- https://cn-sec.com/archives/4657406.html
- https://www.ddpoc.com/DVB-2025-10305.html
- https://cn-sec.com/archives/4673779.html
---

# 维达外贸客户关系管理系统AccountAction.jsp存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UX7rzZh0yGZTL527UNx5tRYla28zrYADaHtcsyz1PMAwqGaX2YQih9Fx__5gkeOG4Acg58XKuCQ6VGcr6aMqzryG8XdCzQzpepNMOIz1h3iiXeQqP_8DMK43V4Tp3LQrsVtmh-4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：维达外贸客户关系管理系统
- **收录日期**：2025-11-04
- **PoC 状态**：Not yet public

## 描述

维达外贸客户关系管理系统中的AccountAction.jsp存在SQL注入漏洞，攻击者可以通过向该页面提交特制的输入，绕过应用程序的安全机制，直接执行恶意SQL查询。这可能导致数据库中的敏感信息被泄露、篡改或删除，进而严重危害系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10308.html
- https://cn-sec.com/archives/4657406.html
- https://www.ddpoc.com/DVB-2025-10305.html
- https://cn-sec.com/archives/4673779.html
