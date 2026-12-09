---
title: HashiCorp go-retryablehttp 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: HTTP
published: '2024-06-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vqv3746yXFRlcqCE-IF5OlYnmiMuPt0rfcrQ6f3b052tuBpRkAMAL43cJoLPZidYy4hf8h0Qha9U9jUrmwjOZlMRpSxvWytCCtsOFZXR
references: []
---

# HashiCorp go-retryablehttp 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vqv3746yXFRlcqCE-IF5OlYnmiMuPt0rfcrQ6f3b052tuBpRkAMAL43cJoLPZidYy4hf8h0Qha9U9jUrmwjOZlMRpSxvWytCCtsOFZXR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：HTTP
- **收录日期**：2024-06-26
- **PoC 状态**：Not yet public

## 描述

go-retryablehttp是HashiCorp开源的一个 Go 中的可重试 HTTP 客户端。 Hashicorp go-retryablehttp 0.7.7之前版本存在安全漏洞，该漏洞源于在将 URL 写入日志文件时未对其进行清理，导致将敏感的 HTTP 基本身份验证凭据写入日志文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
