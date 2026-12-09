---
title: SpringBlade /api/blade-develop/datasource/list 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: spring
product: SpringBlade
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y4PcGQyLEXRl32mqft2DdTUBmM12m5JDyaUzqlTT1-Dl9ovVep-8wlV9MwqLM5uvHOmpbZPXU6NR_LDK5_vGSxFYZLhFxGCcGqvhVLxcaQBlg3ilZysr7g
references:
- https://www.ddpoc.com/DVB-2024-8145.html
- https://cn-sec.com/archives/3377078.html
- https://cn-sec.com/archives/3063208.html
- https://cn-sec.com/archives/4645196.html
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://www.ddpoc.com/DVB-2024-6250.html
- https://blog.csdn.net/2301_80127209/article/details/139805389
---

# SpringBlade /api/blade-develop/datasource/list 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y4PcGQyLEXRl32mqft2DdTUBmM12m5JDyaUzqlTT1-Dl9ovVep-8wlV9MwqLM5uvHOmpbZPXU6NR_LDK5_vGSxFYZLhFxGCcGqvhVLxcaQBlg3ilZysr7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：SpringBlade
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

SpringBlade 是一个由商业级项目升级优化而来的微服务架构，提供基于React和Vue的两个前端框架用于快速搭建企业级的SaaS多租户微服务平台。&nbsp;/api/blade-develop/datasource/list接口存在信息泄露漏洞，未授权的攻击者可以通过该漏洞获取服务器大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8145.html
- https://cn-sec.com/archives/3377078.html
- https://cn-sec.com/archives/3063208.html
- https://cn-sec.com/archives/4645196.html
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://www.ddpoc.com/DVB-2024-6250.html
- https://blog.csdn.net/2301_80127209/article/details/139805389
