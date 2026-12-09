---
title: SugarCRM-REST反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: sugarcrm
product: SugarCRM
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rFU6a1_dPnlgk5ZlwzGKQ-6r_n9LPpE5qnZGrXydZrR3rxNaihXukgCXfam8Nu3eJZn3vyNx3-w
references:
- https://www.ddpoc.com/DVB-2021-1520.html
---

# SugarCRM-REST反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rFU6a1_dPnlgk5ZlwzGKQ-6r_n9LPpE5qnZGrXydZrR3rxNaihXukgCXfam8Nu3eJZn3vyNx3-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：SugarCRM
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】SugarCRM 【涉及版本】SugarCRM <= 6.5.23 PHP5 < 5.6.25 PHP7 < 7.0.10 【漏洞描述】CRM程序对攻击者恶意构造的序列化数据进行了反序列化的处理，从而使攻击者可以在未授权状态下执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1520.html
