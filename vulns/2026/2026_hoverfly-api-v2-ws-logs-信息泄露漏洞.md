---
title: Hoverfly /api/v2/ws/logs 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: Hoverfly
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IpX0hahu5-xf6FhuJ30bcJBnf9-rHWb7MLZVQuBkgv5GjMAsJcKOBnX0DDyMZlHYfW_Fx-W_bgwV3DVooQSsK6zqtWnp3A
references:
- https://gobysec.net/updates#
---

# Hoverfly /api/v2/ws/logs 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IpX0hahu5-xf6FhuJ30bcJBnf9-rHWb7MLZVQuBkgv5GjMAsJcKOBnX0DDyMZlHYfW_Fx-W_bgwV3DVooQSsK6zqtWnp3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Hoverfly
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

Hoverfly是一款开源的API模拟和测试工具，广泛应用于微服务开发、API测试、服务虚拟化等场景。它能够捕获和重放HTTP/HTTPS流量，支持中间件扩展、状态管理、延迟模拟等功能，帮助开发者在开发和测试阶段模拟各种API行为。Hoverfly的 /api/v2/ws/logs WebSocket接口存在信息泄露漏洞，未授权的攻击者可通过建立WebSocket连接并发送key消息，获取Hoverfly的完整日志信息，包括代理请求和响应的详细内容、中间件执行命令、请求头、请求体等敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
