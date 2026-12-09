---
title: PowerJob /job/list 接口未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: powerjob
product: PowerJob
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JkVXJtBksfByM8BfTK3fD4IIDPCL-IiADEQnfyiqfAJjFKfKMpCjvOpL9pQt9Y_pisWmsp550VZA74zCqo5_g18InzY9HofDzA
references:
- https://gobysec.net/updates#PowerJob
---

# PowerJob /job/list 接口未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JkVXJtBksfByM8BfTK3fD4IIDPCL-IiADEQnfyiqfAJjFKfKMpCjvOpL9pQt9Y_pisWmsp550VZA74zCqo5_g18InzY9HofDzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PowerJob
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

PowerJob（原OhMyScheduler）是全新一代分布式调度与计算框架，能让您轻松完成作业的调度与繁杂任务的分布式计算。攻击者可通过 &nbsp;/job/list 未授权访问漏洞获取整个系统的任务信息，可能会最终导致系统处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#PowerJob
