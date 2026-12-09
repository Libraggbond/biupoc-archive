---
title: Fastify ContentTypeParser拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Fastify
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hTObtiswm31Q8HcWKyymgy6xKLjeR_UfmLV-emWLNooaSY0KuMJxYx5hCm2NK_x0-RczkyJfQJnARxLy3G5qjsFaP_U
references: []
---

# Fastify ContentTypeParser拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hTObtiswm31Q8HcWKyymgy6xKLjeR_UfmLV-emWLNooaSY0KuMJxYx5hCm2NK_x0-RczkyJfQJnARxLy3G5qjsFaP_U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Fastify
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

Fastify存在拒绝服务漏洞。此漏洞是由于对于用户发送的请求中content-type字段校验不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
