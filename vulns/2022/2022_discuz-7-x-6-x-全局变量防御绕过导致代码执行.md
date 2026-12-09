---
title: Discuz 7.x/6.x 全局变量防御绕过导致代码执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Discuz
published: '2022-07-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wQWEwJ1Hm9RCRZ_bzicu66W05YYwhjbKE-FaHc4mNfG0sBMX6mpba62_ElBnv5xrcBJ2tISX_di_60S6NcioNRIICf5j8Z2zWqiINR9ZLZweNCB5
references:
- https://www.ddpoc.com/DVB-2022-3737.html
---

# Discuz 7.x/6.x 全局变量防御绕过导致代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wQWEwJ1Hm9RCRZ_bzicu66W05YYwhjbKE-FaHc4mNfG0sBMX6mpba62_ElBnv5xrcBJ2tISX_di_60S6NcioNRIICf5j8Z2zWqiINR9ZLZweNCB5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Discuz
- **收录日期**：2022-07-05
- **PoC 状态**：Not yet public

## 描述

由于php5.3.x版本里php.ini的设置里request_order默认值为GP，导致$_REQUEST中不再包含$_COOKIE，我们通过在Cookie中传入$GLOBALS来覆盖全局变量，造成代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3737.html
