---
title: 大华 DSS 视频管理系统 attachment_clearTempFile.action接口存在SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: 大华
product: 大华DSS视频管理系统
published: '2024-02-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n56uUllN88bQ8gA0SEL1oZ33Oh8tvD5M4MziMf7YgFVcb4NQor_IFEEN6CFFIpV0_Te7yQYhx5rZfrkAPI4LeJUDPsIrNYNlOiKSub4OtmC3cWm3tB8si2qQVDF7j6wSt0UOFg7rAuizhs8TDA
references:
- https://www.ddpoc.com/DVB-2024-6128.html
---

# 大华 DSS 视频管理系统 attachment_clearTempFile.action接口存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n56uUllN88bQ8gA0SEL1oZ33Oh8tvD5M4MziMf7YgFVcb4NQor_IFEEN6CFFIpV0_Te7yQYhx5rZfrkAPI4LeJUDPsIrNYNlOiKSub4OtmC3cWm3tB8si2qQVDF7j6wSt0UOFg7rAuizhs8TDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：大华DSS视频管理系统
- **收录日期**：2024-02-05
- **PoC 状态**：Not yet public

## 描述

大华DSS视频管理系统是一套专业的视频监控管理平台，它提供了一系列的功能模块以满足不同场景下的监控需求。其在attachment_clearTempFile.action接口bean.RecId处存在SQL注入，攻击者可以利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6128.html
