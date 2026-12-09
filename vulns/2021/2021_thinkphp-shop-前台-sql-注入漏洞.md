---
title: Thinkphp Shop 前台 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SHOP++
published: '2021-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tDVNjpf6LNzn_xKsE0MH-WdbAJCkBxIfr5NsoLh8Fn01zZ9I9dt9aP5LNSFubQbVhq629TmoXkWok4wsU6A
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Thinkphp%20shop/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://qkl.seebug.org/vuldb/ssvid-96921
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/Thinkphp%20shop/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2021-910284
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-17067
- https://cn-sec.com/archives/3322076.html
---

# Thinkphp Shop 前台 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tDVNjpf6LNzn_xKsE0MH-WdbAJCkBxIfr5NsoLh8Fn01zZ9I9dt9aP5LNSFubQbVhq629TmoXkWok4wsU6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SHOP++
- **收录日期**：2021-03-15
- **PoC 状态**：Not yet public

## 描述

TPshop开源商城系统( Thinkphp shop的简称 )，是深圳搜豹网络有限公司开发的一套多商家模式的商城系统。适合企业及个人快速构建个性化网上商城。包含PC+IOS客户端+Adroid客户端+微商城，系统PC+后台是基于ThinkPHP MVC构架开发的跨平台开源软件，设计得非常灵活，具有模块化架构体系和丰富的功能，易于与第三方应用系统无缝集成，在设计上，包含相当全面，以模块化架构体系，让应用组合变得相当灵活，功能也相当丰富。 其历史版本存在一处 SQL 注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Thinkphp%20shop/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://qkl.seebug.org/vuldb/ssvid-96921
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/Thinkphp%20shop/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/Thinkphp%20Shop%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.md
- https://avd.aliyun.com/detail?id=AVD-2021-910284
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-17067
- https://cn-sec.com/archives/3322076.html
