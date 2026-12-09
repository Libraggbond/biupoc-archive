---
title: Squid Proxy HTTP Chunked 解码拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Squid
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ymIAiZXKsrPGmW8TzefNXm82tnOU2n-Pvj_rkwMszog8Dc6BIz1gzKBBLeGgcQ1WfuH3ySPELkFVihJ96gbAin82psHUHCjYNlfORw
references: []
---

# Squid Proxy HTTP Chunked 解码拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ymIAiZXKsrPGmW8TzefNXm82tnOU2n-Pvj_rkwMszog8Dc6BIz1gzKBBLeGgcQ1WfuH3ySPELkFVihJ96gbAin82psHUHCjYNlfORw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Squid
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

Squid 代理中存在拒绝服务漏洞，该漏洞是由于应用在处理HTTP chunked消息时无限递归导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
