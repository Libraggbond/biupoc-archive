---
title: Fortinet FortiEDR 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: fortinet
product: Fortinet FortiEDR
published: '2022-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nYQm1FN-VFay0FlPgIU_qld2WA_7OnCG-AItuZiloOGjeEA6M27gTeBYsa3_wjrASVoXJe_LCQFU37Q
references:
- https://stack.chaitin.com/vuldb/detail/059bb2cf-2110-47db-994f-7c2aeb8cabfa
---

# Fortinet FortiEDR 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nYQm1FN-VFay0FlPgIU_qld2WA_7OnCG-AItuZiloOGjeEA6M27gTeBYsa3_wjrASVoXJe_LCQFU37Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Fortinet FortiEDR
- **收录日期**：2022-07-19
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiEDR是美国Fortinet公司的一个从头开始构建的端点安全解决方案。 Fortinet FortiEDR存在跨站脚本漏洞，该漏洞源于未充分清理用户提供的数据。远程攻击者利用该漏洞诱骗受害者跟踪特制链接，并在易受攻击的用户浏览器中执行任意 HTML 和脚本代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/059bb2cf-2110-47db-994f-7c2aeb8cabfa
