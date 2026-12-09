---
title: Microsoft Office SharePoint 服务器 help.aspx 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: microsoft
product: Microsoft Office SharePoint
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r7-y72MdtjxjCxbcfXFD4GpOvc-gRNOdL1OSZOgHeZtxCGSpdJinWxFO8MjxGmWkutkE17MFsauZoIsyBWjxAIFToMBGW8v19XT53UawYW87RoMq2zSmfqoLMgvZ
references: []
---

# Microsoft Office SharePoint 服务器 help.aspx 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r7-y72MdtjxjCxbcfXFD4GpOvc-gRNOdL1OSZOgHeZtxCGSpdJinWxFO8MjxGmWkutkE17MFsauZoIsyBWjxAIFToMBGW8v19XT53UawYW87RoMq2zSmfqoLMgvZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Microsoft Office SharePoint
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

Microsoft SharePoint Server 多个版本中的_layouts/help.aspx中存在跨站脚本漏洞，使得远程攻击者可以通过cid0参数注入任意HTML和脚本代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
