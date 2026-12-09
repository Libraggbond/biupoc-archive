---
title: 赛蓝企业管理系统GetCssFile任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: 赛蓝
product: 赛蓝企业管理系统
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C5wsVtgPQQERUfFVU-gZOikGOmhLBt8QtpjDnQBHOEjmXGrSnLJnnhJm3mwAShQA90GexgOwLBeyictSQSiIA8K0Ne5oVFXuRWzd9_ryO0EFqXbrlQ
references: []
---

# 赛蓝企业管理系统GetCssFile任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C5wsVtgPQQERUfFVU-gZOikGOmhLBt8QtpjDnQBHOEjmXGrSnLJnnhJm3mwAShQA90GexgOwLBeyictSQSiIA8K0Ne5oVFXuRWzd9_ryO0EFqXbrlQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：赛蓝企业管理系统
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

赛蓝企业管理系统存在任意文件读取漏洞。此漏洞是由于GetCssFile接口对用户上传的参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
