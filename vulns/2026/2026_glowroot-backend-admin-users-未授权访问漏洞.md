---
title: Glowroot /backend/admin/users 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Glowroot
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XBm5jZLQB8FIfS0UtUuHcj_NxKPK6W9mbU7jR0A2Qt0gsVA8qj42xVOuP34JL5Mz2DcSaHqI2ewhcU7pWrlf6_GLBA3YsGBFmjwdWS8T
references:
- https://avd.aliyun.com/detail?id=AVD-2022-1141651
---

# Glowroot /backend/admin/users 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XBm5jZLQB8FIfS0UtUuHcj_NxKPK6W9mbU7jR0A2Qt0gsVA8qj42xVOuP34JL5Mz2DcSaHqI2ewhcU7pWrlf6_GLBA3YsGBFmjwdWS8T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Glowroot
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

Glowroot是Glowroot基金会推出的开源Java应用性能监控（APM）平台，是企业级应用性能管理的首选工具。该产品采用Java开发，提供实时性能监控、事务追踪、内存分析、线程分析等功能，广泛应用于微服务架构、云原生应用、企业级Java应用等场景。Glowroot /backend/admin/users 接口存在未授权访问漏洞，攻击者无需认证即可访问管理用户接口，获取系统用户信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-1141651
