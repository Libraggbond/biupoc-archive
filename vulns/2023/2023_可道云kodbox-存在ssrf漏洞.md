---
title: 可道云KodBox 存在SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: ''
product: 可道云KodBox
published: '2023-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ldHYx7Y2wa_F1rLBlP2Fr581rSI8wImmXOn9r-3b8I56OZyPbnmIPDqpRaixurZ3WaUDxA-hL-Ov3hg
references:
- https://stack.chaitin.com/vuldb/detail/5f36adc5-ef10-4e78-a37e-d5ca82fb1869
---

# 可道云KodBox 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ldHYx7Y2wa_F1rLBlP2Fr581rSI8wImmXOn9r-3b8I56OZyPbnmIPDqpRaixurZ3WaUDxA-hL-Ov3hg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：可道云KodBox
- **收录日期**：2023-12-16
- **PoC 状态**：Not yet public

## 描述

kodbox是一个网络文件管理器。 kalcaddle kodbox 1.48 版本存在代码问题漏洞，该漏洞源于对参数路径的操纵会导致服务器端请求伪造。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5f36adc5-ef10-4e78-a37e-d5ca82fb1869
