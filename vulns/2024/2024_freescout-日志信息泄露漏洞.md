---
title: FreeScout 日志信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: FreeScout
published: '2024-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rp80jbmP8YT139smP2I6I5jTXkx8YB6uVmk_YuZrtjt3JwZOZPeLFscNqY5wYV-6NCDqDR3ae16Y06y1XA
references: []
---

# FreeScout 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rp80jbmP8YT139smP2I6I5jTXkx8YB6uVmk_YuZrtjt3JwZOZPeLFscNqY5wYV-6NCDqDR3ae16Y06y1XA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：FreeScout
- **收录日期**：2024-03-19
- **PoC 状态**：Not yet public

## 描述

FreeScout是使用 PHP（Laravel 框架）构建的超轻量级且功能强大的免费开源帮助台和共享收件箱。 FreeScout 1.8.124之前版本存在日志信息泄露漏洞，该漏洞源于组件/econversation/ajax-html/send_log存在日志信息泄露漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
