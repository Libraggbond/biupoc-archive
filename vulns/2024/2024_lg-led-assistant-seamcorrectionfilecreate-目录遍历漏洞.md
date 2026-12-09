---
title: LG LED Assistant seamCorrectionFileCreate 目录遍历漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: ''
product: LG LED Assistant
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZiUWs9imaL7TDxkqrWQyacnR_Sv8SVOgVPbMl1v0L4pJGSsiYJesEougViSYQqUFRu1rYMuM_iZ436RcgatkoHakJ4xgws7eLaoiI36b7MndrrIBwg
references: []
---

# LG LED Assistant seamCorrectionFileCreate 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZiUWs9imaL7TDxkqrWQyacnR_Sv8SVOgVPbMl1v0L4pJGSsiYJesEougViSYQqUFRu1rYMuM_iZ436RcgatkoHakJ4xgws7eLaoiI36b7MndrrIBwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：LG LED Assistant
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

Management.js的/api/management/seamCorrectionFileCreate中存在目录遍历漏洞，该漏洞是由于应用对fileName参数的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
