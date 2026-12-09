---
title: Rocketmq Broker弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: Rocketmq Broker
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BWv2qEbiS9FXAkx2h3Y6v-uXG8d-K9ICmYGI0n1ay6Wu4-pmmkl-aXKwipu7QWrlA91xCTs2bA
references:
- https://stack.chaitin.com/vuldb/detail/95aa8b07-aa60-424d-aab6-ed9b21cf44d1
---

# Rocketmq Broker弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BWv2qEbiS9FXAkx2h3Y6v-uXG8d-K9ICmYGI0n1ay6Wu4-pmmkl-aXKwipu7QWrlA91xCTs2bA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Rocketmq Broker
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

RocketMQ是一个分布式消息和流数据平台，具有低延迟、高性能、高可靠性、万亿级容量和灵活的可扩展性。当攻击者破解了其Broker的凭据后，可以获取大量敏感信息，或者结合其他授权后的漏洞进行远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/95aa8b07-aa60-424d-aab6-ed9b21cf44d1
