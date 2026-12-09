---
title: 用友NC Cloud sprmonitorservlet 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kON05sj16BCPy9Buk8fapJsCaGIIXie2lMFHtUklwjr7Ql1f3CAVJYDDjye0ymY6xe6zsg1rV6nPTcKu7alfq0Yhf530Fm2Me1NTW32C
references: []
---

# 用友NC Cloud sprmonitorservlet 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kON05sj16BCPy9Buk8fapJsCaGIIXie2lMFHtUklwjr7Ql1f3CAVJYDDjye0ymY6xe6zsg1rV6nPTcKu7alfq0Yhf530Fm2Me1NTW32C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
