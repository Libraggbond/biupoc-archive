---
title: OpenFaaS开源faas框架-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: OpenFaaS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HqL1NyIUCmnABJ4Mq-Ji1f0zabhVGt0r6FADGljWt8RSESLr92hXMB4LO3wm8yvu2B1-4A0czutHlQ8x1kDrFQI2KQ
references:
- https://www.ddpoc.com/DVB-2021-465.html
---

# OpenFaaS开源faas框架-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HqL1NyIUCmnABJ4Mq-Ji1f0zabhVGt0r6FADGljWt8RSESLr92hXMB4LO3wm8yvu2B1-4A0czutHlQ8x1kDrFQI2KQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：OpenFaaS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】OpenFaaS 【漏洞描述】OpenFaaS是一个利用Docker在任何硬件或者云上让任何进程或者容器成为一个Serverless功能的开源框架。OpenFaaS未设置合理的验证直接暴露在外网，攻击者可以直接访问OpenFaaS所有的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-465.html
