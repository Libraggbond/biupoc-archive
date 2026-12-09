---
title: EasySite Xstream 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: xstream_project
product: XStream
published: '2025-07-04 10:38:08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CBjJpfxW8HwfXPWM_h0VQbsG0u7YiJc5jRVHzpcyI7dTwu1AqfZGy-ZgOtUB6WJl5XoLcH9jyv5cQSTA
references:
- https://cn-sec.com/archives/4276873.html
- https://www.ctfiot.com/263427.html
- https://www.modb.pro/db/186844
- https://cn-sec.com/archives/4294684.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# EasySite Xstream 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CBjJpfxW8HwfXPWM_h0VQbsG0u7YiJc5jRVHzpcyI7dTwu1AqfZGy-ZgOtUB6WJl5XoLcH9jyv5cQSTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：XStream
- **收录日期**：2025-07-04 10:38:08
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4276873.html
- https://www.ctfiot.com/263427.html
- https://www.modb.pro/db/186844
- https://cn-sec.com/archives/4294684.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
