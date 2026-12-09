---
title: 通达OA在retrieve_pwd.php参数SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kE26nOoAMVX5ZQoR1eTrQF0R6IsEikgz0fjbx9opbn8PNz77I3SdRouBLPQ63CyEO4AT_629THzWag5_uzRdzLFy-VC4
references:
- https://www.ddpoc.com/DVB-2021-2149.html
---

# 通达OA在retrieve_pwd.php参数SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kE26nOoAMVX5ZQoR1eTrQF0R6IsEikgz0fjbx9opbn8PNz77I3SdRouBLPQ63CyEO4AT_629THzWag5_uzRdzLFy-VC4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

较早期的通达OA在retrieve_pwd.php文件的username参数过滤不严，导致存在SQL注入漏洞。攻击者可以通过BOOL注入的方法较快捷的获取内部数据库存储的敏感数据信息，包括用户数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2149.html
