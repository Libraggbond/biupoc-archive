---
title: Hadoop YARN ResourceManager 未授权访问
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Hadoop YARN ResourceManager
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KQuEV1LKmlh5XB1gBFBU1W4K-c4EqVqsLlqiPmur4ywicHEFjp6TBZzU9zFn22cBZD1pnVS50XhK7zBxav0JUn80RJQ
references:
- https://www.ddpoc.com/DVB-2021-2113.html
---

# Hadoop YARN ResourceManager 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KQuEV1LKmlh5XB1gBFBU1W4K-c4EqVqsLlqiPmur4ywicHEFjp6TBZzU9zFn22cBZD1pnVS50XhK7zBxav0JUn80RJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Hadoop YARN ResourceManager
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

Hadoop是一个由Apache基金会所开发的分布式系统基础架构，YARN是hadoop系统上的资源统一管理平台，其主要作用是实现集群资源的统一管理和调度，可以把MapReduce计算框架作为一个应用程序运行在YARN系统之上，通过YARN来管理资源。简单的说，用户可以向YARN提交特定应用程序进行执行，其中就允许执行相关包含系统命令。YARN提供有默认开放在8088和8090的RESTAPI（默认前者）允许用户直接通过API进行相关的应用创建、任务提交执行等操作，如果配置不当，RESTAPI将会开放在公网导致未授权访问的问题，那么任何黑客则就均可利用其进行远程命令执行，从而进行挖矿等行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2113.html
