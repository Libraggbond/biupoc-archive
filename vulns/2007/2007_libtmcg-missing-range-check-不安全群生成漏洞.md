---
title: LibTMCG Missing Range Check 不安全群生成漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: ''
product: LibTMCG
published: '2007-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E2IYlLXhiPO0cL4joZZnexBN-eGezRHz4B3npqtM6HjBcqr4r5u6_rMvPMTwhGObptFkwiCCqdlO-BwXJWp1XAUQOMPrNTCiNBSOHg5tmg
references:
- https://stack.chaitin.com/vuldb/detail/e2057c43-1daf-411e-937b-6fb357c4622d
---

# LibTMCG Missing Range Check 不安全群生成漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E2IYlLXhiPO0cL4joZZnexBN-eGezRHz4B3npqtM6HjBcqr4r5u6_rMvPMTwhGObptFkwiCCqdlO-BwXJWp1XAUQOMPrNTCiNBSOHg5tmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：LibTMCG
- **收录日期**：2007-05-14
- **PoC 状态**：Not yet public

## 描述

LibTMCG 没有执行范围检查来避免"trivial group generators"，这使得攻击者可以获得私人卡片的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e2057c43-1daf-411e-937b-6fb357c4622d
