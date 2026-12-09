---
title: Kafka 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Kafka
published: '2024-06-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6FDX-af9S8XljjTF3UOfEA2uwiieRI0L5_5VRAWgE-t9s2C-VJIWcB2lBobsLA
references:
- https://stack.chaitin.com/vuldb/detail/32a1f002-0b12-4814-8606-8044520cabfc
---

# Kafka 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6FDX-af9S8XljjTF3UOfEA2uwiieRI0L5_5VRAWgE-t9s2C-VJIWcB2lBobsLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Kafka
- **收录日期**：2024-06-11
- **PoC 状态**：Not yet public

## 描述

Apache Kafka 是一种分布式流处理平台。Kafka 弱口令漏洞使得攻击者可以通过使用默认或简单的用户名/密码组合来获得对 Kafka 服务的控制。这种配置可能来自于使用默认设置或不充分的安全策略。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/32a1f002-0b12-4814-8606-8044520cabfc
