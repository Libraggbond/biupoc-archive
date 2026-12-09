---
title: 泛微E-Mobile 存在弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: 泛微
product: 泛微E-Mobile
published: '2024-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6PJ5pgJOzug5HzLtI89XkQ2ryZYRDH1mOfFdh3WeLYhk-7sJIQRx-1fkJeDMS9rNUEMQ05DyF2xbqrTIvjq_
references:
- https://stack.chaitin.com/vuldb/detail/a1dc1562-9159-483a-9016-ceb594033d21
---

# 泛微E-Mobile 存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6PJ5pgJOzug5HzLtI89XkQ2ryZYRDH1mOfFdh3WeLYhk-7sJIQRx-1fkJeDMS9rNUEMQ05DyF2xbqrTIvjq_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：泛微E-Mobile
- **收录日期**：2024-04-23
- **PoC 状态**：Not yet public

## 描述

泛微e-mobile移动管理平台存在硬编码口令msgadmin/Weaver#2012!@#，攻击者可利用该口令以超级管理员身份登录管理后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a1dc1562-9159-483a-9016-ceb594033d21
