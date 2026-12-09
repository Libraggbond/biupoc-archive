---
title: Sun-GlassFish商业兼容应用服务器META-INF-文件遍历
cve: ''
severity: 中危
type: 目录遍历
vendor: ''
product: Sun-GlassFish
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BMgK2nhzL1cdLypTZN10KaW5TECgZncb9907fyipkuFxKnKqpzJ1kJVaxWOWiPAhyB0zxWGy9W2LLJAyArk3ZWsooxjYC1uKFGDy8MPcSPKm_9Ak8Otg8Q
references:
- https://www.ddpoc.com/DVB-2021-614.html
---

# Sun-GlassFish商业兼容应用服务器META-INF-文件遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BMgK2nhzL1cdLypTZN10KaW5TECgZncb9907fyipkuFxKnKqpzJ1kJVaxWOWiPAhyB0zxWGy9W2LLJAyArk3ZWsooxjYC1uKFGDy8MPcSPKm_9Ak8Otg8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：Sun-GlassFish
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Sun-GlassFish 【涉及版本】Sun-GlassFish 4.0~4.1 【漏洞描述】Sun-GlassFish开源版商业兼容应用服务器/theme/META-INF/文件存在路径遍历漏洞，java语义中会把"%c0%ae"解析为"\uC0AE"，最后转义为ASCCII字符的"."（点），造成路径遍历漏洞，直接访问攻击者想要的敏感数据，攻击者可以轻易的获取更高的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-614.html
