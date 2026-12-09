---
title: 泛微OA getFileViewUrl 服务端请求伪造漏洞
cve: ''
severity: 中危
type: SSRF
vendor: 泛微
product: 泛微OA
published: '2024-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z25Gu1ZdCkPoPXsRq-p3ciePtN0NBoa0QkM7QsWVt8T4zJ17pwD1FSbQtHnctkrHHWwa72GGnbtu4AfU6dgJ0mCMPLYXReAlW0ZzcOr3
references:
- https://stack.chaitin.com/vuldb/detail/42dec4f9-a39a-468e-8858-58f6b10964c3
---

# 泛微OA getFileViewUrl 服务端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z25Gu1ZdCkPoPXsRq-p3ciePtN0NBoa0QkM7QsWVt8T4zJ17pwD1FSbQtHnctkrHHWwa72GGnbtu4AfU6dgJ0mCMPLYXReAlW0ZzcOr3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：泛微OA
- **收录日期**：2024-07-08
- **PoC 状态**：Not yet public

## 描述

SSRF漏洞，即服务器端请求伪造漏洞，是由于服务器端应用程序在处理客户端请求时，未正确验证和过滤URL参数，导致攻击者可以通过构造特定的URL参数，使服务器发起到内部网络或本地的请求。这种漏洞允许攻击者获取内部服务的敏感信息，执行内部网络扫描，甚至可能触发内部服务的漏洞，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/42dec4f9-a39a-468e-8858-58f6b10964c3
