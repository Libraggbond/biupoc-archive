---
title: Foxit Reader和PhantomPDF远程代码执行漏洞（CNVD-2016-06997）
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Reader
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/axl9o9SzOYuH23hIOnyYmQxG3VWn-3jEl_i9fth4BCKe3yzWS8AUekBlxUn_ZRb4DWEb2TSXs_Bkzqk7n5feC7mKd57SZ0CsdmNlDCFNEphyvgMvty7xj-NJTB4fXshZwQ
references:
- https://avd.aliyun.com/detail?id=AVD-2016-6865
- https://avd.aliyun.com/search?q=cnvd&page=948
- https://www.securityweek.com/foxit-patches-rce-flaws-reader-phantompdf/
- https://zone.ci/e/tags/?tagname=foxitsoftware
- https://zblog.zone.ci/?tags=6344&page=127
- https://www.tenable.com/plugins/nessus/102682
---

# Foxit Reader和PhantomPDF远程代码执行漏洞（CNVD-2016-06997）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/axl9o9SzOYuH23hIOnyYmQxG3VWn-3jEl_i9fth4BCKe3yzWS8AUekBlxUn_ZRb4DWEb2TSXs_Bkzqk7n5feC7mKd57SZ0CsdmNlDCFNEphyvgMvty7xj-NJTB4fXshZwQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Reader
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Foxit Reader是中国福昕（Foxit）软件公司的出品的一款小型的PDF文档查看和打印程序，PhantomPDF是一个商业版。Foxit Reader和PhantomPDF 8.0.0.624以及更早的版本存在安全漏洞，当打开精心构造的PDF文件时，可触发堆破坏（Heap Corruption）漏洞，攻击者可利用该漏洞远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2016-6865
- https://avd.aliyun.com/search?q=cnvd&page=948
- https://www.securityweek.com/foxit-patches-rce-flaws-reader-phantompdf/
- https://zone.ci/e/tags/?tagname=foxitsoftware
- https://zblog.zone.ci/?tags=6344&page=127
- https://www.tenable.com/plugins/nessus/102682
