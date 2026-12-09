---
title: 用友分析云druid未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: apache
product: 用友分析云
published: '2023-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dnVF7Go7Nr8WreeGGevxqFW9VYZL2YYTZMXNePc23cR4WstT7ARHVIBKVMkgCZELqPQ5_aWxbY4dzhP0CnoM_zOdkjE
references:
- https://www.ddpoc.com/DVB-2023-5785.html
---

# 用友分析云druid未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dnVF7Go7Nr8WreeGGevxqFW9VYZL2YYTZMXNePc23cR4WstT7ARHVIBKVMkgCZELqPQ5_aWxbY4dzhP0CnoM_zOdkjE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：用友分析云
- **收录日期**：2023-12-20
- **PoC 状态**：Not yet public

## 描述

用友分析云存在druid未授权访问漏洞，用友分析云默认启动druid，未对druid做登录认证，导致任意用户可直接访问druid，读取session、数据库配置、SQL监控、Spring监控、查看JsonApi。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5785.html
