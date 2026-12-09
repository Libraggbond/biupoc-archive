---
title: Array.pop中Type混淆导致代码执行漏洞
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: ''
product: Array.pop
published: '2019-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jFQyIIXEupLn1-ISif4b80ZDCizKJG9A1rlNLwiu75UP6oFaxKdeCZz46T3k2qjzAt0gpOKsQL505isi6DmU8xLve8xbMqWIbw
references:
- https://stack.chaitin.com/vuldb/detail/c99517b1-82c1-44fa-b293-0250e56eb9cf
---

# Array.pop中Type混淆导致代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jFQyIIXEupLn1-ISif4b80ZDCizKJG9A1rlNLwiu75UP6oFaxKdeCZz46T3k2qjzAt0gpOKsQL505isi6DmU8xLve8xbMqWIbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Array.pop
- **收录日期**：2019-07-23
- **PoC 状态**：Not yet public

## 描述

由于Array.pop中的问题，操作JavaScript对象时可能会出现type混淆漏洞。这可能导致可利用的崩溃。我们意识到在wild有滥用这个漏洞进行目标性攻击。此漏洞会影响Firefox ESR &lt;60.7.1，Firefox &lt;67.0.3和Thunderbird &lt;60.7.2。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c99517b1-82c1-44fa-b293-0250e56eb9cf
