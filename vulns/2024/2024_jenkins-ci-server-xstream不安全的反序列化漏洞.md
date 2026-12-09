---
title: Jenkins CI Server XStream不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: jenkins
product: Jenkins
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HxQ1WCifRVR8KbxaAJ5KdKGPuaviPA639aDiu8LMfG_n_KKrSTh4oPZ7tnHxBsEHCytGOp2UOp9apK1QfaT-0glnK1UOXZrybN-d26lWkmImOw
references: []
---

# Jenkins CI Server XStream不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HxQ1WCifRVR8KbxaAJ5KdKGPuaviPA639aDiu8LMfG_n_KKrSTh4oPZ7tnHxBsEHCytGOp2UOp9apK1QfaT-0glnK1UOXZrybN-d26lWkmImOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Jenkins
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Jenkins CI Server中存在不安全的反序列化漏洞。该漏洞是由于在Groovy库中包含的XStream库存在不安全的反序列化导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
