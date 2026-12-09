---
title: SparkShop /uploadFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024
vendor: ''
product: SparkShop
published: '2024-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_FDno1IemgoSOwJRbnuNMTRhhEywT4oe_xHPrgMqF0b9Mp8P313ZpdsfN500aiqVWP8Lneq-Dyb1T81kn8YxgQpndw
references: []
---

# SparkShop /uploadFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_FDno1IemgoSOwJRbnuNMTRhhEywT4oe_xHPrgMqF0b9Mp8P313ZpdsfN500aiqVWP8Lneq-Dyb1T81kn8YxgQpndw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024
- **影响产品**：SparkShop
- **收录日期**：2024-08-26
- **PoC 状态**：Not yet public

## 描述

SparkShop商城是一个基于thinkphp6 + elementui的开源免费可商用的高性能商城系统。该系统支持多种商城形式，包括小程序商城、H5商城、公众号商城、PC商城以及App商城，并且支持页面DIY、秒杀、优惠券、积分、分销、会员等级等多种营销功能。其 uploadFile 接口存在任意文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
