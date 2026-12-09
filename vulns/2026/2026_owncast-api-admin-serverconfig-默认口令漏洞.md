---
title: Owncast /api/admin/serverconfig 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: owncast_project
product: Owncast
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WCJtoaB4k7nhnWW2NBe9IfXdE1NvBdI4yKF7HADeMg0NZ5ulny7ntpkd3VdH62yQl5imHG50i60DFKoWbUm0efyECYealIJXfJVqVIU
references:
- https://owncast.online/docs/configuration/
- https://owncast.online/quickstart/configure/
- https://owncast.online/api/latest/
- https://github.com/owncast/owncast/issues/3105
- https://github.com/owncast/owncast/issues/2320
- https://owncast.online/quickstart/manual/
- https://owncast.online/troubleshoot/change-streamkey/
---

# Owncast /api/admin/serverconfig 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WCJtoaB4k7nhnWW2NBe9IfXdE1NvBdI4yKF7HADeMg0NZ5ulny7ntpkd3VdH62yQl5imHG50i60DFKoWbUm0efyECYealIJXfJVqVIU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Owncast
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Owncast是一款开源的自托管实时视频流媒体服务器，由Owncast项目社区开发和维护，提供直播推流、视频转码、嵌入式聊天、实时观众统计、社交媒体集成和自定义主题等核心功能，广泛应用于个人创作者直播、企业内部培训、在线教育和社区活动直播等场景。Owncast默认管理员凭据为admin:abc123，攻击者可利用该默认凭据通过HTTP Basic认证访问管理员API接口，获取服务器完整配置信息，控制流媒体服务，造成严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://owncast.online/docs/configuration/
- https://owncast.online/quickstart/configure/
- https://owncast.online/api/latest/
- https://github.com/owncast/owncast/issues/3105
- https://github.com/owncast/owncast/issues/2320
- https://owncast.online/quickstart/manual/
- https://owncast.online/troubleshoot/change-streamkey/
