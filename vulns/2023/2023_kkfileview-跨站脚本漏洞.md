---
title: kkFileView 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: keking
product: kkFileView
published: '2023-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wf7dvJ4xJ2rqDPu7Qh9ub-SgHT_WTJXXfW3HkrSm4SwN7cbjD0PQdq0Ibu9r4D35n2FcZjqscHs
references:
- https://stack.chaitin.com/vuldb/detail/d45b56c4-3f65-4d36-889c-6639cf769a60
---

# kkFileView 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wf7dvJ4xJ2rqDPu7Qh9ub-SgHT_WTJXXfW3HkrSm4SwN7cbjD0PQdq0Ibu9r4D35n2FcZjqscHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：kkFileView
- **收录日期**：2023-02-02
- **PoC 状态**：Not yet public

## 描述

Keking kkFileView是中国凯京科技（Keking）公司的一个 Spring-Boot 打造文件文档在线预览项目。 kkFileView v4.1.0版本存在安全漏洞，该漏洞源于其/controller/OnlinePreviewController.java组件对url参数的操作允许攻击者实现跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d45b56c4-3f65-4d36-889c-6639cf769a60
