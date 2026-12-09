---
title: Keking kkFileView 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: keking
product: kkFileView
published: '2022-05-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jtg-lck6pyTInA8qGyiH4oB8WMobDJz4_ud2dFHYmXLgpgvdCEaHJHChRUqaR6AwNWZcL0xnPXTRXOI99N6E
references:
- https://stack.chaitin.com/vuldb/detail/8cc97d60-ddfc-4b8a-b8d9-d1af65a0bb5a
---

# Keking kkFileView 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jtg-lck6pyTInA8qGyiH4oB8WMobDJz4_ud2dFHYmXLgpgvdCEaHJHChRUqaR6AwNWZcL0xnPXTRXOI99N6E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：kkFileView
- **收录日期**：2022-05-25
- **PoC 状态**：Not yet public

## 描述

Keking KkFileview是中国凯京科技（Keking）公司的一个 Spring-Boot 打造文件文档在线预览项目。 kkFileView 4.0.0版本存在安全漏洞，该漏洞源于。通过 /controller/OnlinePreviewController.java 中的 url 参数发现存在跨站点脚本 (XSS) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8cc97d60-ddfc-4b8a-b8d9-d1af65a0bb5a
