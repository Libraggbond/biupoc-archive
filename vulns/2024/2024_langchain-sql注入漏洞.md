---
title: LangChain SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: LangChain
published: '2024-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_C64pB0ebiOVDjUj9S175fpUKgy9e6JchkrktB_1H3tgl9Bm_YkvmRbXL6j_BXU8bFI
references: []
---

# LangChain SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_C64pB0ebiOVDjUj9S175fpUKgy9e6JchkrktB_1H3tgl9Bm_YkvmRbXL6j_BXU8bFI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：LangChain
- **收录日期**：2024-10-31
- **PoC 状态**：Not yet public

## 描述

LangChain是LangChain开源的一个用于开发由大型语言模型 （LLM） 提供支持的应用程序的框架。 LangChain 0.2.5版本存在SQL注入漏洞，该漏洞源于可通过提示注入实现SQL注入，可能导致未经授权的数据操纵、数据泄露、通过删除所有数据而导致的拒绝服务(DoS)、多租户安全环境漏洞以及数据完整性问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
