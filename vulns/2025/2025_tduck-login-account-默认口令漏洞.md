---
title: TDuck /login/account 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: TDuck
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pTLVoalfKungfVGS_0LlAnt1KGWEuyL2sws1Suh9sn4ZKcIqGgLh5xOxJPrb8uMtDgy58vi6o0Pq1afBp_y_ut7r
references:
- https://github.com/TDuckCloud/tduck-survey-form
- https://www.knowsafe.com/ti/info/0/998716
- https://github.com/TDuckCloud/tduck-survey-form/issues
---

# TDuck /login/account 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pTLVoalfKungfVGS_0LlAnt1KGWEuyL2sws1Suh9sn4ZKcIqGgLh5xOxJPrb8uMtDgy58vi6o0Pq1afBp_y_ut7r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：TDuck
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

TDuck 是一款用于创建在线表单的工具。该漏洞为默认口令漏洞，攻击者可以通过使用默认的管理员账户（admin@tduckcloud.com）和密码（123456）登录系统，从而获取管理员权限，可能导致敏感信息泄露、数据篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/TDuckCloud/tduck-survey-form
- https://www.knowsafe.com/ti/info/0/998716
- https://github.com/TDuckCloud/tduck-survey-form/issues
