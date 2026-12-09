---
title: DependencyCheck 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: DependencyCheck
published: '2024-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KkvIb29C9zsy56hMR7fuYUooJXgISkdG8qYZLhBiEO6WuClWLzB8dpI4LgeLHhG5iN-s8NvNdPOlDjp5AyX077dIQQ
references: []
---

# DependencyCheck 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KkvIb29C9zsy56hMR7fuYUooJXgISkdG8qYZLhBiEO6WuClWLzB8dpI4LgeLHhG5iN-s8NvNdPOlDjp5AyX077dIQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：DependencyCheck
- **收录日期**：2024-01-23
- **PoC 状态**：Not yet public

## 描述

DependencyCheck是一种软件组合分析 (SCA) 工具，它尝试检测项目依赖项中包含的公开披露的漏洞。 DependencyCheck存在安全漏洞。攻击者利用该漏洞从日志文件中恢复 NVD API 密钥。以下产品及版本受到影响：DependencyCheck for Maven 9.0.0版本至9.0.6版本、CLI 9.0.0版本至9.0.5版本、Ant 9.0.0版本至9.0.5版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
