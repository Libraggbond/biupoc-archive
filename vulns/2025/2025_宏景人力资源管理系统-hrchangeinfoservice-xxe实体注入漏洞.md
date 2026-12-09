---
title: 宏景人力资源管理系统 HrChangeInfoService XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景 人力资源 管理系统
published: '2025-06-12 17:26:38'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zV5zUG6dYt62pES8ostQ4myj-_5keh1-mG7SeAHn8ER9AJQCBIOAba2UYbHqzg-LZKZppJgkx5Hwr1fkc9nr-3tt0woKckcaTJHPmpKs5Cdp-shkks0L0XI82CUqidMCulsY
references:
- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://mrxn.net/page/18
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 宏景人力资源管理系统 HrChangeInfoService XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zV5zUG6dYt62pES8ostQ4myj-_5keh1-mG7SeAHn8ER9AJQCBIOAba2UYbHqzg-LZKZppJgkx5Hwr1fkc9nr-3tt0woKckcaTJHPmpKs5Cdp-shkks0L0XI82CUqidMCulsY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景 人力资源 管理系统
- **收录日期**：2025-06-12 17:26:38
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://mrxn.net/page/18
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
