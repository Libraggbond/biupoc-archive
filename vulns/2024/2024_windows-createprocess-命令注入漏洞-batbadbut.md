---
title: Windows CreateProcess 命令注入漏洞 (BatBadBut)
cve: ''
severity: 高危
type: Injection
vendor: microsoft
product: Windows
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DsPvCdmiNWy0noKM5X9eQDPT41fRlyIlTMzJDI-T3zjQ3gqsj1x4rQu5tNZ5TuK-_k6cNKWnuMziiTW-d0GUOdpbf7DvF6XrvhJRCEoflQ
references: []
---

# Windows CreateProcess 命令注入漏洞 (BatBadBut)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DsPvCdmiNWy0noKM5X9eQDPT41fRlyIlTMzJDI-T3zjQ3gqsj1x4rQu5tNZ5TuK-_k6cNKWnuMziiTW-d0GUOdpbf7DvF6XrvhJRCEoflQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Windows
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

Windows 中多个编程语言（Rust\PHP）中存在命令注入漏洞（漏洞被命名为 BatBadBut）。该漏洞源于在满足特定条件时，间接依赖于 CreateProcess 函数的 Windows 应用程序存在命令注入问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
