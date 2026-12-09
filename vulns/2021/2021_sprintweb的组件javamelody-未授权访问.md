---
title: SprintWeb的组件JavaMelody-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: Java
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uZmrvXcFxmHgdzV_7nNMsxkKxLQYNGo7veJ1W0Jzc3NuULFv7-GLBMWXbJtibi_A6-rnCjNPUPgfTFRD9HU0P5pSAgPAz_g
references:
- https://www.ddpoc.com/DVB-2021-311.html
---

# SprintWeb的组件JavaMelody-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uZmrvXcFxmHgdzV_7nNMsxkKxLQYNGo7veJ1W0Jzc3NuULFv7-GLBMWXbJtibi_A6-rnCjNPUPgfTFRD9HU0P5pSAgPAz_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Java
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】JavaMelody 【漏洞描述】JavaMelody是一个用来对java应用进行监控的组件。通过该组件，用户可以以图表形式对内存，cpu，session，sql进行监控。该组件存在未授权访问，可直接查看监控内容，还可做增删改查等敏感操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-311.html
