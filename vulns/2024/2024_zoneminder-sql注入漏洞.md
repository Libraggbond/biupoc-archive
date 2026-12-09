---
title: ZoneMinder SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: zoneminder
product: ZoneMinder
published: '2024-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n_ZQ0i4MrCr_LgT5P0oShHWLBKvW3QkcvKMaW7N_xBHa6cklvjzHKvw6onlOgDrptWyV
references: []
---

# ZoneMinder SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n_ZQ0i4MrCr_LgT5P0oShHWLBKvW3QkcvKMaW7N_xBHa6cklvjzHKvw6onlOgDrptWyV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：ZoneMinder
- **收录日期**：2024-11-02
- **PoC 状态**：Not yet public

## 描述

ZoneMinder是ZoneMinder开源的一套开源的视频监控软件系统。该系统支持IP、USB和模拟摄像机等。 ZoneMinder 1.37.64及之前1.37.X版本存在SQL注入漏洞，该漏洞源于web/ajax/event.php容易受到基于布尔值的SQL注入的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
