---
title: Grafana 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: grafana
product: Grafana
published: '2023-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-WCX6NVk7sruLeS7BnfLKnQH6Mqwp3rdd6ZFmhrPCierspXMLROZsgCLhvvIigFJ
references:
- https://stack.chaitin.com/vuldb/detail/bf0069d5-36aa-4d81-b169-e15fc3fe126d
---

# Grafana 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-WCX6NVk7sruLeS7BnfLKnQH6Mqwp3rdd6ZFmhrPCierspXMLROZsgCLhvvIigFJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Grafana
- **收录日期**：2023-01-05
- **PoC 状态**：Not yet public

## 描述

弱口令漏洞是当密码设置过于简单时出现的问题，而在Grafana中，如果默认或者用户设定的密码过于简单，就使得攻击者可以轻松猜出或者利用工具暴力破解。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/bf0069d5-36aa-4d81-b169-e15fc3fe126d
