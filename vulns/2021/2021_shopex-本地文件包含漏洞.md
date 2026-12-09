---
title: ShopEX-本地文件包含漏洞
cve: ''
severity: 低危
type: 本地文件包含
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CAIdOZFT7zZbyzsgCPXQ650t-Kiy1Ry-XpKaMG1S0E3HB3wQfFcdK9tVaaKX0vFeP8Vz5mZj9PFZ5Q
references:
- https://www.ddpoc.com/DVB-2021-1438.html
---

# ShopEX-本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CAIdOZFT7zZbyzsgCPXQ650t-Kiy1Ry-XpKaMG1S0E3HB3wQfFcdK9tVaaKX0vFeP8Vz5mZj9PFZ5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：本地文件包含
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ShopEX api 【漏洞描述】 shopex中shop_api.php文件中$act参数未过滤导致文件包含漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1438.html
