---
title: D-Link DCS Cameras认证绕过漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: d-link
product: D-Link
published: '2023-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8tcrm56J2J0dE3VIhKP2Sl5xVbtHv8TZm9WpuCwtB7E6IlfCBhC4qzy44PJoLP_FJkJf57U5mtfZUzI0z_NA
references:
- https://www.ddpoc.com/DVB-2023-4829.html
---

# D-Link DCS Cameras认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8tcrm56J2J0dE3VIhKP2Sl5xVbtHv8TZm9WpuCwtB7E6IlfCBhC4qzy44PJoLP_FJkJf57U5mtfZUzI0z_NA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：D-Link
- **收录日期**：2023-08-04
- **PoC 状态**：Not yet public

## 描述

D-Link DCS Cameras是多功能监控解决方案。 DCS-930Lv1.04、1.02允许未经认证的攻击者获取设备的配置，设备配置可通过访问下列URL获得：<device IPaddress>/frame/GetConfig。攻击者可利用此漏洞取得管理员密码，，进而通过undocumented/docmd.htm网页在受影响设备上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4829.html
