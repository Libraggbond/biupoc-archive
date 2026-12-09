---
title: Google Chrome PerformPromiseAll and PerformPromiseAny内存损坏漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: Google Chrome
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TGC0ilyBTLxsuly7Oa6rIY7jaFtW7UY_1OM5gu1vVHn8GxL2KaPqDBmUwEIb5TVJwR7RV5W17_lPJuFhsNdlJ4tdIhydiN0Kfg0ncnxMCVU1
references: []
---

# Google Chrome PerformPromiseAll and PerformPromiseAny内存损坏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TGC0ilyBTLxsuly7Oa6rIY7jaFtW7UY_1OM5gu1vVHn8GxL2KaPqDBmUwEIb5TVJwR7RV5W17_lPJuFhsNdlJ4tdIhydiN0Kfg0ncnxMCVU1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Google Chrome
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

Google Chrome 中存在内存损坏漏洞。Torque函数PerformPromiseAll和PerformPromiseAny在处理特定的javascript代码时可能会发生内存损坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
