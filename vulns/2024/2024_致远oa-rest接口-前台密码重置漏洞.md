---
title: 致远OA rest接口 前台密码重置漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: 致远
product: 致远OA
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OFMzvVxl2xmY5gByTJz1qz23X53nCZFzKDGry88thYWYPLUJdSBPtvAKLNQarXKYjkx-wv7NMHp-z-Xpsib0L3lm2RWoBNk
references:
- https://stack.chaitin.com/vuldb/detail/263c029c-aa71-4b92-aff9-f1f5d127e23f
---

# 致远OA rest接口 前台密码重置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OFMzvVxl2xmY5gByTJz1qz23X53nCZFzKDGry88thYWYPLUJdSBPtvAKLNQarXKYjkx-wv7NMHp-z-Xpsib0L3lm2RWoBNk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：致远OA
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

致远OA 前台rest接口重置密码漏洞，可以重置系统中默认账户，使用重置后的密码通过接口获取cookie后可getshell，此组合拳可以实现致远的前台RCE。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/263c029c-aa71-4b92-aff9-f1f5d127e23f
