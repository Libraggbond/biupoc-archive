---
title: 亿邮v4 /php/report/include/config.inc-信息泄漏漏洞
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: 亿邮v4
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MTaMqCXbE6yq-vDn8v6-GB6SeWmsVq6TwpUXBu51usZ3o6o1u0UQpcJN16x9fu5cvEZEg0fQejzpERzZceT0DbPlaxeFlZZuDagWcTmL7_k
references:
- https://www.ddpoc.com/DVB-2021-970.html
---

# 亿邮v4 /php/report/include/config.inc-信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MTaMqCXbE6yq-vDn8v6-GB6SeWmsVq6TwpUXBu51usZ3o6o1u0UQpcJN16x9fu5cvEZEg0fQejzpERzZceT0DbPlaxeFlZZuDagWcTmL7_k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：亿邮v4
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】亿邮 【漏洞描述】该产品在/php/report/include/config.inc文件未设置访问授权并且直接泄露了敏感信息：数据库账号、密码等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-970.html
