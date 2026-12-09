---
title: KramerAV VIA GO²存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: KramerAV VIA GO²
published: '2023-06-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x_UKHcPw54a0Xl2_02q2R40sqDHiCz3TS8x4e2KveWE6-puB1ETr_h2dY-l-Mi0fZQIMYd3F0yc_8W_2SmprY3A
references:
- https://www.ddpoc.com/DVB-2023-4468.html
---

# KramerAV VIA GO²存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x_UKHcPw54a0Xl2_02q2R40sqDHiCz3TS8x4e2KveWE6-puB1ETr_h2dY-l-Mi0fZQIMYd3F0yc_8W_2SmprY3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：KramerAV VIA GO²
- **收录日期**：2023-06-10
- **PoC 状态**：Not yet public

## 描述

VIAGO是一款仅提供演示功能的设备。它允许两个演示者同时在屏幕上演示，并支持全1080p60视频的流播放。由于该设备没有做出正确过滤攻击者可以构造恶意sql语句获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4468.html
