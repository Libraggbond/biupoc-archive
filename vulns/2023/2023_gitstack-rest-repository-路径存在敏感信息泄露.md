---
title: GitStack /rest/repository/ 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: GitStack
published: '2023-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/02jYZ6El8LsmCZt4PAZYoU9QAWYMgyvXbFT45q9O1E35K_um0FgcxpBQrVTpQpu2oqh9sGft4j9UjhdFmzANt9xeoNl3u1exgcme0y2S-hnwYA
references: []
---

# GitStack /rest/repository/ 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/02jYZ6El8LsmCZt4PAZYoU9QAWYMgyvXbFT45q9O1E35K_um0FgcxpBQrVTpQpu2oqh9sGft4j9UjhdFmzANt9xeoNl3u1exgcme0y2S-hnwYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：GitStack
- **收录日期**：2023-03-23
- **PoC 状态**：Not yet public

## 描述

GitStack是一款Windows平台上优秀的Git可视化服务端应用，GitStack2.3.10存在未授权任意仓库信息泄漏漏洞 攻击者可以未授权获取GitStack服务器的私有仓库名，可获取大量敏感信息，可以结合任意用户添加漏洞，进而精确获取指定仓库内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
