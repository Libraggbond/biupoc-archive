---
title: Dubbo Admin jwt signSecret 硬编码漏洞
cve: ''
severity: 高危
type: 不安全的配置
vendor: ''
product: Dubbo Admin
published: '2023-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V8obncnlMxnEVyqpnEMnwtww5isWBMxGvQ44-fPcUomhYxn0PIDc0ByByHawJgPttlPkV1C7QahpjMHOE4p4j81vnQ
references:
- https://stack.chaitin.com/vuldb/detail/fa6de0ef-4453-442d-8b3a-0e003835daa4
---

# Dubbo Admin jwt signSecret 硬编码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V8obncnlMxnEVyqpnEMnwtww5isWBMxGvQ44-fPcUomhYxn0PIDc0ByByHawJgPttlPkV1C7QahpjMHOE4p4j81vnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的配置
- **影响产品**：Dubbo Admin
- **收录日期**：2023-11-17
- **PoC 状态**：Not yet public

## 描述

Dubbo Admin是Apache Dubbo的一个重要组件，它主要用于管理Dubbo服务提供者和消费者，为Dubbo框架提供了一个可视化的管理界面。 在 0.6.0及以下的版本中存在一个默认的 JWT 密钥导致攻击者可以伪造管理员用户

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/fa6de0ef-4453-442d-8b3a-0e003835daa4
