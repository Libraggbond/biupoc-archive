---
title: ThinkPHP X-Forwarded-For 头存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S-SC410Qi5W5la1avoMiU0SQ7uK1p9yKpaSYWYsuopY47nlfBnbfs8BQFKSShf2PMB0K3WhhC0ZGvk1m_ss4S9P-E7HC_i6TqA
references:
- https://stack.chaitin.com/vuldb/detail/74797883-59ca-43b7-81b8-d55e671ad4a8
---

# ThinkPHP X-Forwarded-For 头存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S-SC410Qi5W5la1avoMiU0SQ7uK1p9yKpaSYWYsuopY47nlfBnbfs8BQFKSShf2PMB0K3WhhC0ZGvk1m_ss4S9P-E7HC_i6TqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

ThinkPHP是一个免费开源的PHP开发框架。ThinkPHP框架X-Forwarded-For存在SQL注入漏洞，可获取相关数据，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/74797883-59ca-43b7-81b8-d55e671ad4a8
