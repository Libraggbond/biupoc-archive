---
title: Jenkins Credentials Plugin 存储型跨站脚本漏洞
cve: ''
severity: ''
type: XSS
vendor: jenkins
product: Jenkins
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MtSC0o-R3DRjPrIBRupmaedBCMCTpyQa8UpUg50oVUV0UVovlwu3FFDYc2W2ucMrVT6gboCTSA7E2J4_8YtyQUxObWF7aiI5sS8CB3_Kkqs8
references: []
---

# Jenkins Credentials Plugin 存储型跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MtSC0o-R3DRjPrIBRupmaedBCMCTpyQa8UpUg50oVUV0UVovlwu3FFDYc2W2ucMrVT6gboCTSA7E2J4_8YtyQUxObWF7aiI5sS8CB3_Kkqs8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：XSS
- **影响产品**：Jenkins
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Jenkins Credentials插件中存在存储型跨站脚本漏洞。该漏洞是由于对用户输入的name和description参数的验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
