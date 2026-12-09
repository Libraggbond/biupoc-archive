---
title: Apache Pulsar /pulsar-manager/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: apache
product: Apache Pulsar
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aihhhfOK4UVlLLipXBqVLdChRPe4phQj7Iy-PZg5P4sni-v5AJz4Bm8x40Jm5pUlubqkIon7uw2Ybs0CLZNHMg8Pb5nFjOErwtOe-A
references:
- https://github.com/apache/pulsar-manager/blob/master/README.md
- https://github.com/apache/pulsar/discussions/24183
- https://pulsar.apache.org/docs/4.1.x/administration-pulsar-manager/
- https://seclists.org/oss-sec/2020/q4/231
- https://github.com/apache/pulsar-manager/issues/451
- https://www.cybersecurity-help.cz/vdb/SB2020121805
- https://github.com/apache/pulsar-manager/issues/399
- https://pulsar.apache.org/security/
- https://www.streamvisor.com/articles/pulsar-manager-troubleshooting-guide
---

# Apache Pulsar /pulsar-manager/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aihhhfOK4UVlLLipXBqVLdChRPe4phQj7Iy-PZg5P4sni-v5AJz4Bm8x40Jm5pUlubqkIon7uw2Ybs0CLZNHMg8Pb5nFjOErwtOe-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Apache Pulsar
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

Apache Pulsar 是 Apache 软件基金会开源的分布式发布-订阅消息系统，采用计算与存储分离的云原生架构设计。该产品支持多租户、持久化消息存储、Geo 复制等企业级特性，提供灵活的消息传递模型（独占、故障转移、共享订阅），广泛应用于金融、电商、物联网等高并发、低延迟场景，是大规模事件流处理和实时数据管道的核心基础设施。Apache Pulsar /pulsar-manager/login 接口存在默认口令漏洞，攻击者可利用默认凭据登录管理后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/apache/pulsar-manager/blob/master/README.md
- https://github.com/apache/pulsar/discussions/24183
- https://pulsar.apache.org/docs/4.1.x/administration-pulsar-manager/
- https://seclists.org/oss-sec/2020/q4/231
- https://github.com/apache/pulsar-manager/issues/451
- https://www.cybersecurity-help.cz/vdb/SB2020121805
- https://github.com/apache/pulsar-manager/issues/399
- https://pulsar.apache.org/security/
- https://www.streamvisor.com/articles/pulsar-manager-troubleshooting-guide
