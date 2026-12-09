---
title: IDocView /doc/upload 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: IDocView
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eobv1PDF89kpU8pz8nGTOzC2H8x8uGZVKqOu9LUfggg1-GSrldSCZZF62ayKMSlu3S7qwWUcCgXjckLGLc5f_yt5
references: []
---

# IDocView /doc/upload 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eobv1PDF89kpU8pz8nGTOzC2H8x8uGZVKqOu9LUfggg1-GSrldSCZZF62ayKMSlu3S7qwWUcCgXjckLGLc5f_yt5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：IDocView
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

iDocView 是一个在线文档预览系统，其 /doc/upload 接口存在任意文件读取漏洞。未授权的攻击者可以利用此接口并携带默认 token 读取服务器上的敏感文件信息，导致系统处于极度不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
