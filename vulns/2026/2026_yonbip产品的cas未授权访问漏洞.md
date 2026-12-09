---
title: YonBIP产品的cas未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: ''
published: '2026-09-01 15:47:54'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u3TYNHwFX-0xbw2K-3bPTmKn4zA1PyRkGB8TUp2j6jMnvsLfFf4XPE5-brMcursb62shqCAqK1LIhkHPbQBoV9dI
references:
- https://stack.chaitin.com/vuldb/detail/2d39959b-1e50-4193-8f58-6867b2e0a9f9
---

# YonBIP产品的cas未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u3TYNHwFX-0xbw2K-3bPTmKn4zA1PyRkGB8TUp2j6jMnvsLfFf4XPE5-brMcursb62shqCAqK1LIhkHPbQBoV9dI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **收录日期**：2026-09-01 15:47:54
- **PoC 状态**：Not yet public

## 描述

用友YonBIP旗舰版友户通CAS接口存在用户认证逻辑绕过漏洞。攻击者可利用该漏洞绕过认证机制，直接登录任意账户，导致系统权限失控，存在数据泄露、篡改及业务中断等严重风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2d39959b-1e50-4193-8f58-6867b2e0a9f9
