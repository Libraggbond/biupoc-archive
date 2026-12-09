---
title: Apache Arrow 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: apache
product: Apache Arrow
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GC-Xn0hrhd3wRciQlwKykODy2IiXXXJZCKb0Z1o6vAcfQHrSVfDX4BdcMoxB4I1lBRTi87gltTCuks5GtRJtlw
references: []
---

# Apache Arrow 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GC-Xn0hrhd3wRciQlwKykODy2IiXXXJZCKb0Z1o6vAcfQHrSVfDX4BdcMoxB4I1lBRTi87gltTCuks5GtRJtlw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Apache Arrow
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

Apache Arrow是美国阿帕奇（Apache）基金会的一款用于内存数据处理的跨语言开发平台。该平台支持C、C++、C＃、Go和Java等编程语言，并提供进程间通信等功能。 Apache Arrow 存在日志信息泄露漏洞，该漏洞源于在某些错误情况下，日志可能包含传递给 AssumeRoleWithWebIdentity 的 OIDC 令牌。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
