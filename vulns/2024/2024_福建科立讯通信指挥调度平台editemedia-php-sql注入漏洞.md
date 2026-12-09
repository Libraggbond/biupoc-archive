---
title: 福建科立讯通信指挥调度平台editemedia.php sql注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 福建科立讯通信指挥调度平台
published: '2024-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Af3wtdDCM2oYB56lq0utU3Qc4kVdzQTIYjb5fal7UwJN4j2D5H_yzsAkOVosorsPQa1sDBPn7xI1D-mz1U3gWcGP11yKV9sXnmdNokSR2oIlbC9Ci8FJtW2YiK02Fg2h
references:
- https://www.ddpoc.com/DVB-2024-6518.html
---

# 福建科立讯通信指挥调度平台editemedia.php sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Af3wtdDCM2oYB56lq0utU3Qc4kVdzQTIYjb5fal7UwJN4j2D5H_yzsAkOVosorsPQa1sDBPn7xI1D-mz1U3gWcGP11yKV9sXnmdNokSR2oIlbC9Ci8FJtW2YiK02Fg2h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：福建科立讯通信指挥调度平台
- **收录日期**：2024-03-22
- **PoC 状态**：Not yet public

## 描述

在20240318之前的福建科立讯通信指挥调度平台中发现了一个漏洞。该漏洞被归类为关键级别，影响文件/api/client/editemedia.php的未知部分。通过操纵参数number/enterprise_uuid可导致SQL注入。攻击可能会远程发起。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6518.html
