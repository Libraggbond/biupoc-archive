---
title: KubeSphere控制台弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: KubeSphere
published: '2024-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-mTtrk_JklxNGKGCGP73rv7_TtxaD98KiyU4S9GcWCRiGqN51oSLpYLacJqDy3AIkYSnezWAMFKojeanWg
references:
- https://stack.chaitin.com/vuldb/detail/30106d27-6c1c-4206-8d5c-33f98c521dd6
---

# KubeSphere控制台弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-mTtrk_JklxNGKGCGP73rv7_TtxaD98KiyU4S9GcWCRiGqN51oSLpYLacJqDy3AIkYSnezWAMFKojeanWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：KubeSphere
- **收录日期**：2024-05-11
- **PoC 状态**：Not yet public

## 描述

KubeSphere是一款开源的容器平台，它基于Kubernetes构建，提供了一系列企业级容器服务和应用管理功能。当攻击者通过弱口令进入该平台后，可控制其中的管控的全部虚拟容器，造成大量权限丢失数据泄露问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/30106d27-6c1c-4206-8d5c-33f98c521dd6
