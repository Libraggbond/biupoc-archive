---
title: Linux Kernel TIPC Stack 缓冲区溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: Linux Kernel TIPC Stack
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s1XKoulejBBLPWSyKa1CIr8K84dVvEji5g_7yIJNDDnXwOYYHDhnTtvVXv6Cr3EY0pp0GfrDJvpRiy5ard6t2iBRxSYMsThO
references: []
---

# Linux Kernel TIPC Stack 缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s1XKoulejBBLPWSyKa1CIr8K84dVvEji5g_7yIJNDDnXwOYYHDhnTtvVXv6Cr3EY0pp0GfrDJvpRiy5ard6t2iBRxSYMsThO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：Linux Kernel TIPC Stack
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Linux内核的TIPC模块中存在堆栈缓冲区溢出漏洞。该漏洞是由于对用户提供的输入数据大小验证不足造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
