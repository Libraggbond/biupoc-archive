---
title: TVMOBili HTTP Request拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: TVMOBili
published: '2024-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tojc1ze7WxJbv5nvgvSWzxNE7P-BYk0s4pWpQVEUyu5Oo78VA9cqE8uxzTe6MGd0eOW3SnQJ6T0RWA5thqFC-Q
references: []
---

# TVMOBili HTTP Request拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tojc1ze7WxJbv5nvgvSWzxNE7P-BYk0s4pWpQVEUyu5Oo78VA9cqE8uxzTe6MGd0eOW3SnQJ6T0RWA5thqFC-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：TVMOBili
- **收录日期**：2024-03-29
- **PoC 状态**：Not yet public

## 描述

TVMOBiLi 2.1.0.3974之前版本的HttpUtils.dll中存在多个栈缓冲区溢出漏洞，攻击者可以向服务器的TCP/30888端口发送HTTP请求，通过GET或HEAD方法中的超长字符串造成拒绝服务攻击（tvMobiliService服务崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
