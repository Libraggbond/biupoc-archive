---
title: Taier存在JWT硬编码漏洞，
cve: ''
severity: 中危
type: 鉴权绕过
vendor: ''
product: Taier
published: '2024-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DOjX7eIWw0RoGJzBDe-XVniO8yBj_tnvfDpamXfoEimB4NcvEKYOC7XBbpFpYesdnd4pqAeULhoPZWM
references:
- https://www.ddpoc.com/DVB-2024-5987.html
---

# Taier存在JWT硬编码漏洞，

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DOjX7eIWw0RoGJzBDe-XVniO8yBj_tnvfDpamXfoEimB4NcvEKYOC7XBbpFpYesdnd4pqAeULhoPZWM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：Taier
- **收录日期**：2024-01-17
- **PoC 状态**：Not yet public

## 描述

Taier 是一个开源的分布式 DAG 调度系统，专注不同任务的提交和调度。旨在降低 ETL开发成本，解决任务之间复杂的依赖关系和提交、调度、运维带来的上手成本。 由于开发者使用硬编码，导致攻击者可以伪造jwt token实现权限绕过随意访问后台数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5987.html
