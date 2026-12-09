---
title: 金华迪加现场大屏互动系统 /Modules/module.php SQL 注入漏洞
cve: ''
severity: 高危
type: HW-2025,SQL注入
vendor: ''
product: 金华迪加
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bj2QKCZ0ui-2fjifGBAI7N89C50uRaUyl8tg4c4kN0a7d-9oxA0NWU0jWjE6jNH6oupFqK-XUVOxHQm6c4oHjxkUC1q78OuSCqsA2IvxUcXqW57mtZtTtcIL0wJYx-cJh88
references:
- https://bdziyi.com/58465/
- https://bdziyi.com/58467/
- https://cn-sec.com/archives/3933087.html
- https://ddpoc.com/DVB-2025-9018.html
- https://cn-sec.com/archives/3934646.html
- https://ddpoc.com/DVB-2025-9045.html
- https://cn-sec.com/archives/3542295.html
---

# 金华迪加现场大屏互动系统 /Modules/module.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bj2QKCZ0ui-2fjifGBAI7N89C50uRaUyl8tg4c4kN0a7d-9oxA0NWU0jWjE6jNH6oupFqK-XUVOxHQm6c4oHjxkUC1q78OuSCqsA2IvxUcXqW57mtZtTtcIL0wJYx-cJh88) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,SQL注入
- **影响产品**：金华迪加
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

金华迪加现场大屏互动系统的 /Modules/module.php 接口存在SQL注入漏洞。攻击者可以通过构造恶意的SQL语句发送至该接口，执行任意SQL命令，可能导致敏感数据泄露、数据篡改或数据库破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bdziyi.com/58465/
- https://bdziyi.com/58467/
- https://cn-sec.com/archives/3933087.html
- https://ddpoc.com/DVB-2025-9018.html
- https://cn-sec.com/archives/3934646.html
- https://ddpoc.com/DVB-2025-9045.html
- https://cn-sec.com/archives/3542295.html
