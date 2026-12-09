---
title: Ech0 /api/system/logs 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: lin-snow
product: Ech0
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xHUjD6o7TehLYMHIn8nTSMKncqcp1Ula96UlOSfHYuQyoTBEH1NzKiZCXinfHdkwslsFXmO2lATmupgjPlOxZxHlKA
references:
- https://github.com/advisories/GHSA-w8jj-cwmc-wgq2
- https://www.miggo.io/vulnerability-database/cve/GHSA-w8jj-cwmc-wgq2
- https://synscan.net/vuln/ech0-missing-authorization-on-dashboard-log-endpoints-allows-low-privilege-users-to-access-sensitive-system-logs
- https://vulert.com/vuln-db/ech0-s-missing-authorization-on-system-logs-allows-non-admin-information-disclosure
- https://github.com/advisories/GHSA-cp79-9mwr-wr49
---

# Ech0 /api/system/logs 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xHUjD6o7TehLYMHIn8nTSMKncqcp1Ula96UlOSfHYuQyoTBEH1NzKiZCXinfHdkwslsFXmO2lATmupgjPlOxZxHlKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Ech0
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

Ech0 是一款开源的轻量级 Web 应用程序框架，由开发者 lin-snow 在 GitHub 上维护。该框架旨在为开发者提供简单、高效的 Web 应用开发解决方案，包含用户认证、权限管理、日志记录等核心功能模块，适用于中小型 Web 应用和 API 服务开发场景。Ech0 的 /api/system/logs 接口存在权限校验缺失漏洞，普通用户账号通过 JWT 认证后即可访问系统日志接口，获取包括管理员密码哈希、用户权限配置、系统操作记录等敏感信息，导致严重的信息泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-w8jj-cwmc-wgq2
- https://www.miggo.io/vulnerability-database/cve/GHSA-w8jj-cwmc-wgq2
- https://synscan.net/vuln/ech0-missing-authorization-on-dashboard-log-endpoints-allows-low-privilege-users-to-access-sensitive-system-logs
- https://vulert.com/vuln-db/ech0-s-missing-authorization-on-system-logs-allows-non-admin-information-disclosure
- https://github.com/advisories/GHSA-cp79-9mwr-wr49
