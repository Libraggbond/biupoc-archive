---
title: Growatt Shinelink/-X 系统 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Growatt Shinelink X系统
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1aR-Yg3A7nGxzRCgU4PboH4UDKAVSnRshW-ouUcshJvvsafNfD8TdnGtlxKjJDpxDW9bWQ3wpMJ4k1pPd3MfT6XHNSQVtZLlBQ
references:
- https://www.reddit.com/r/SolarDIY/comments/170b109/growatt_shine_link_default_password/
- https://cve.imfht.com/vendor/Growatt?lang=en
- https://growatt.tech/2025/12/19/default-password-for-growatt-shinephone-and-wifi-setup/
- https://thehackernews.com/2025/03/researchers-uncover-46-critical-flaws.html
- https://diysolarforum.com/threads/growatt-shine-wifi-x-hotspot-default-password.35964/
- https://watts247.com/docs/growatt-wifi-troubleshooting/
- https://github.com/johanmeijer/grott/issues/557
- https://www.onlineairandsolar.com.au/monitoring-your-growatt-inverter/
---

# Growatt Shinelink/-X 系统 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1aR-Yg3A7nGxzRCgU4PboH4UDKAVSnRshW-ouUcshJvvsafNfD8TdnGtlxKjJDpxDW9bWQ3wpMJ4k1pPd3MfT6XHNSQVtZLlBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Growatt Shinelink X系统
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

Growatt ShineLink/-X 是古瑞瓦特推出的RF无线数据采集与监控系统。该漏洞默认凭据为 "admin/admin"。攻击者可以利用默认口令登录后台，可能导致敏感数据泄露和恶意篡改配置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.reddit.com/r/SolarDIY/comments/170b109/growatt_shine_link_default_password/
- https://cve.imfht.com/vendor/Growatt?lang=en
- https://growatt.tech/2025/12/19/default-password-for-growatt-shinephone-and-wifi-setup/
- https://thehackernews.com/2025/03/researchers-uncover-46-critical-flaws.html
- https://diysolarforum.com/threads/growatt-shine-wifi-x-hotspot-default-password.35964/
- https://watts247.com/docs/growatt-wifi-troubleshooting/
- https://github.com/johanmeijer/grott/issues/557
- https://www.onlineairandsolar.com.au/monitoring-your-growatt-inverter/
