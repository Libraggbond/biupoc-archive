---
title: TraggoServer /graphql 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: TraggoServer
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1tBKwQqHKF-vCR0S09T62JRmx-Z8h-ZLKAk6h6wityQuo6W1tnwOKZhh2pNBMBAFTQPMScysxUu-L2DH5rP314QMnQ
references:
- https://github.com/traggo/server
- https://github.com/adysec/POC/blob/main/TraggoServer%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20%E6%BC%8F%E6%B4%9E%20(CVE-2023-34843).md
- https://github.com/zeroChen00/exp-poc/blob/main/TraggoServer%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20%E6%BC%8F%E6%B4%9E%20(CVE-2023-34843).md
- https://traggo.net/dev/setup/
- https://github.com/traggo/server/blob/master/schema.graphql
- https://s4e.io/tools/traggo-time-tracking-server-detection-scanner
---

# TraggoServer /graphql 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1tBKwQqHKF-vCR0S09T62JRmx-Z8h-ZLKAk6h6wityQuo6W1tnwOKZhh2pNBMBAFTQPMScysxUu-L2DH5rP314QMnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：TraggoServer
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

Traggo 时间追踪服务器的 GraphQL 接口存在默认凭据漏洞。系统在初始安装后使用硬编码的默认管理员账户（用户名：admin，密码：admin），且未强制要求用户首次登录时修改密码。攻击者可通过向 /graphql 端点发送 Login 变更请求，使用默认凭据获取管理员权限的身份验证令牌，从而完全控制 Traggo 服务器实例。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/traggo/server
- https://github.com/adysec/POC/blob/main/TraggoServer%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20%E6%BC%8F%E6%B4%9E%20(CVE-2023-34843).md
- https://github.com/zeroChen00/exp-poc/blob/main/TraggoServer%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%20%E6%BC%8F%E6%B4%9E%20(CVE-2023-34843).md
- https://traggo.net/dev/setup/
- https://github.com/traggo/server/blob/master/schema.graphql
- https://s4e.io/tools/traggo-time-tracking-server-detection-scanner
