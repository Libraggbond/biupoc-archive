---
title: 关于NC、NC Cloud、YonBIP高级版存在公共入口反序列化Servlet漏洞修复通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC NC Cloud
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LFkxex3k6uWizbLXxXqejTz5cdDPSpbRV7r9T-wavVdtU9PJhsYT2qMLFCnsFUdBwphWIihkXuRgeYsAmC3ibUA7C1-PYefCh-j043Igh6v0Mqn0jpkKeWYHldCHF9k2ucJjvUQ0EFNRu9QXyXBliI2hCIuLIvI
references:
- https://www.ufida168.com/case_detail/3199.html
---

# 关于NC、NC Cloud、YonBIP高级版存在公共入口反序列化Servlet漏洞修复通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LFkxex3k6uWizbLXxXqejTz5cdDPSpbRV7r9T-wavVdtU9PJhsYT2qMLFCnsFUdBwphWIihkXuRgeYsAmC3ibUA7C1-PYefCh-j043Igh6v0Mqn0jpkKeWYHldCHF9k2ucJjvUQ0EFNRu9QXyXBliI2hCIuLIvI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC NC Cloud
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

NC、NC Cloud、YonBIP高级版公共入口ServiceDispatcherServlet存在反序列化漏洞导致GetShell漏洞，利用漏洞可以在目标服务器上执行任意代码，从而窃取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/3199.html
