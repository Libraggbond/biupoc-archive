---
title: 亮钻科技-iDS联网数字标牌管理系统存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 亮钻科技iDS
published: '2024-01-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rCmazfOYuDPr-APuMeb_m8upRsIRKrc-XVYzQkBKuZ6qhlrfZS5krj2ZFlVWcCrVD3tsJJ6jbE6x-nYqdTUvBBfV4TItDEYisb1FaCrC7Id9WqxdBThoHpD45ilYhg
references:
- https://www.ddpoc.com/DVB-2024-6100.html
---

# 亮钻科技-iDS联网数字标牌管理系统存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rCmazfOYuDPr-APuMeb_m8upRsIRKrc-XVYzQkBKuZ6qhlrfZS5krj2ZFlVWcCrVD3tsJJ6jbE6x-nYqdTUvBBfV4TItDEYisb1FaCrC7Id9WqxdBThoHpD45ilYhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：亮钻科技iDS
- **收录日期**：2024-01-31
- **PoC 状态**：Not yet public

## 描述

由于亮钻科技-iDS联网数字标牌管理系统/Pages/terminal!query接口多个参数未对sql语句做过滤，导致系统存在后台SQL注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6100.html
