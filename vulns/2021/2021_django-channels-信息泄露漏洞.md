---
title: Django Channels 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: djangoproject
product: Django
published: '2021-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MWvjzvJa1cJxocV6UfFRONsdZ_-ewROHA4YH2S8la0-eBxOQqs0GTJStAVASZ9sMmFqZSD0mEQNUfMuKfw
references: []
---

# Django Channels 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MWvjzvJa1cJxocV6UfFRONsdZ_-ewROHA4YH2S8la0-eBxOQqs0GTJStAVASZ9sMmFqZSD0mEQNUfMuKfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Django
- **收录日期**：2021-02-22
- **PoC 状态**：Not yet public

## 描述

Carlton Gibson Django Channels是西班牙Carlton Gibson社区的一个应用框架。提供WebSocket，长轮询HTTP，任务分载和其他异步支持，该框架不仅使您可以自定义行为，还可以为自己的协议和需求编写支持。 Django Channels 3.x before 3.0.3 存在安全漏洞，该漏洞允许远程攻击者可利用该漏洞从不同的请求范围获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
