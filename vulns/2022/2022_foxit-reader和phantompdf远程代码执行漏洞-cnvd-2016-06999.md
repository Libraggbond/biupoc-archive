---
title: Foxit Reader和PhantomPDF远程代码执行漏洞（CNVD-2016-06999）
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Reader
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1c5JSh1ZSDCWm9X1s8uzldGkvsE6oPBBhjSKocgrdxixjV-TAZZ4LVzaUnUegDBeBcbBHzuqbW2HzLzOyCBMVKsR5ipriPiwcNNmEHiM2G_iQTnFMP4g_3jeLc94EUU7bQ
references:
- https://zone.ci/aliyun/ali_nvd/160678.html
- https://zblog.zone.ci/?id=679076
- https://avd.aliyun.com/search?q=cnvd&page=948
- https://www.foxitsoftware.com/support/security-bulletins.php
- https://zone.ci/aliyun/ali_nvd/160677.html
---

# Foxit Reader和PhantomPDF远程代码执行漏洞（CNVD-2016-06999）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1c5JSh1ZSDCWm9X1s8uzldGkvsE6oPBBhjSKocgrdxixjV-TAZZ4LVzaUnUegDBeBcbBHzuqbW2HzLzOyCBMVKsR5ipriPiwcNNmEHiM2G_iQTnFMP4g_3jeLc94EUU7bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Reader
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Foxit Reader是中国福昕（Foxit）软件公司的出品的一款小型的PDF文档查看和打印程序，PhantomPDF是一个商业版。Foxit Reader和PhantomPDF 8.0.0.624以及更早的版本存在安全漏洞，当打开精心构造的PDF文件时，可触发堆内存越界访问（Out-of-Bounds Read）漏洞，攻击者可利用该漏洞远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/160678.html
- https://zblog.zone.ci/?id=679076
- https://avd.aliyun.com/search?q=cnvd&page=948
- https://www.foxitsoftware.com/support/security-bulletins.php
- https://zone.ci/aliyun/ali_nvd/160677.html
