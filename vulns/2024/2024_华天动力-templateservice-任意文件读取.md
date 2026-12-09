---
title: 华天动力-TemplateService-任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: 华天动力
product: 华天动力TemplateService
published: '2024-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tW6zJog4inDHWxo7nm5YieTEUGIyvZ3vQfCQijenEbnnSDFCumIRe0icHa6mfw1jIxtAYCE_MxG3gJ5ZPp_OtPsVz42aOVVWpi8
references:
- https://www.ddpoc.com/DVB-2024-5860.html
---

# 华天动力-TemplateService-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tW6zJog4inDHWxo7nm5YieTEUGIyvZ3vQfCQijenEbnnSDFCumIRe0icHa6mfw1jIxtAYCE_MxG3gJ5ZPp_OtPsVz42aOVVWpi8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：华天动力TemplateService
- **收录日期**：2024-01-03
- **PoC 状态**：Not yet public

## 描述

华天动力OA系统中的TemplateService接口存在一个任意文件读取漏洞，攻击者可以通过构造恶意请求，利用该漏洞读取服务器上的任意文件，包括敏感系统文件和应用程序配置文件等。攻击者可能通过利用此漏洞获取敏感信息，导致潜在的信息泄漏风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5860.html
