---
title: Nacos-Sync未授权漏洞
cve: ''
severity: 中危
type: 鉴权绕过
vendor: nacos
product: Nacos-Sync
published: '2024-01-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9vsOvLKggdTjj7uLFDblq8moRmA7khJ6ZAQx-lG7HOzhy9f3pM089yFQ2IskVIlkcZA
references:
- https://www.ddpoc.com/DVB-2024-5889.html
---

# Nacos-Sync未授权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9vsOvLKggdTjj7uLFDblq8moRmA7khJ6ZAQx-lG7HOzhy9f3pM089yFQ2IskVIlkcZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：Nacos-Sync
- **收录日期**：2024-01-08
- **PoC 状态**：Not yet public

## 描述

Nacos-Sync由于没有进行验证，导致未授权进后台，可在浏览器中直接访问后台地址/#/serviceSync查看敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5889.html
