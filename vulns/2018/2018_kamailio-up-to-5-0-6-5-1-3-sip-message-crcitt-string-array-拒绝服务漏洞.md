---
title: Kamailio up to 5.0.6/5.1.3 SIP Message crcitt_string_array 拒绝服务漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: Kamailio
published: '2018-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2thkICPOOwWmLJNVYtHXLcaW1qM4GWSXBumng-fxZgBhnjLJ3mqdv3-slpAq1s6F9IlEKNVlri4raRMy88tgFctHv1TV_6XUBG8xjH4aBIrWzSubFI7FNU2g4J7puxgXmAIZ0KPD
references:
- https://stack.chaitin.com/vuldb/detail/f40b08f3-00f6-4bd3-b6b5-f08192d39203
---

# Kamailio up to 5.0.6/5.1.3 SIP Message crcitt_string_array 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2thkICPOOwWmLJNVYtHXLcaW1qM4GWSXBumng-fxZgBhnjLJ3mqdv3-slpAq1s6F9IlEKNVlri4raRMy88tgFctHv1TV_6XUBG8xjH4aBIrWzSubFI7FNU2g4J7puxgXmAIZ0KPD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Kamailio
- **收录日期**：2018-09-07
- **PoC 状态**：Not yet public

## 描述

在5.0.7之前的Kamailio和5.1.4之前的5.1.x中，带有无效Via头的精心制作的SIP消息会导致分割错误并崩溃Kamailio。 原因是在crcitt_string_array核心函数中缺少用于计算To标记的CRC哈希的输入验证。 (check_via_address核心函数中还存在一个额外的错误：该函数也没有输入验证。) 这可能导致拒绝服务和可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/f40b08f3-00f6-4bd3-b6b5-f08192d39203
