---
title: 心通达OA getSysMessage存在未授权访问漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: 通达
product: 通达OA
published: '2021-12-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YkVwOP-gMhzB56xpikdvgUYKZ9rYoyLPVsEPQi9gqcFP4gnYM90eGcGhctyY0g8j2C0fIyPZwGhXID8wq4gwRicKirRp1rn5yBAY0LgiIg
references:
- https://www.ddpoc.com/DVB-2021-3098.html
---

# 心通达OA getSysMessage存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YkVwOP-gMhzB56xpikdvgUYKZ9rYoyLPVsEPQi9gqcFP4gnYM90eGcGhctyY0g8j2C0fIyPZwGhXID8wq4gwRicKirRp1rn5yBAY0LgiIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：通达OA
- **收录日期**：2021-12-07
- **PoC 状态**：Not yet public

## 描述

心通达OA是一款搭载了AI人工智能的oa办公工具。心通达OA2021秋实版存在未授权访问漏洞，攻击者可利用/user/findUserByuid?uid=遍历ID获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3098.html
