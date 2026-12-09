---
title: 帆软 FineReport帆软报表 /webroot/decision/nx/report/v9/print/ie/pdf 代码执行漏洞
cve: ''
severity: 高危
type: 代码执行,HW-2025
vendor: 帆软
product: 帆软FineReport
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uxxyLixm9UZWCK4Jt_tUopH436aqM5rpmDM8UUNIGq8_nIP1wDg-WkLrShyfFSUmvU27iVGTbx2CbtitadCIRE1vGImsg77FWE9VMlsfOyIRjQ46oPhyfDamBUy87gdt51nrwAZDyjfCP6mrdkTTdds
references:
- https://www.cnblogs.com/cwkiller/p/18999458
- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://blog.csdn.net/lhh134/article/details/135605627
- https://cn-sec.com/archives/297038.html
- https://www.cnblogs.com/Domren/articles/19505536
- https://help.fanruan.com/finereport/edition-view-60149-57.html
---

# 帆软 FineReport帆软报表 /webroot/decision/nx/report/v9/print/ie/pdf 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uxxyLixm9UZWCK4Jt_tUopH436aqM5rpmDM8UUNIGq8_nIP1wDg-WkLrShyfFSUmvU27iVGTbx2CbtitadCIRE1vGImsg77FWE9VMlsfOyIRjQ46oPhyfDamBUy87gdt51nrwAZDyjfCP6mrdkTTdds) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行,HW-2025
- **影响产品**：帆软FineReport
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

FineReport是一款由帆软公司开发的商业智能工具，广泛应用于企业数据分析和报表生成。FineReport的 /webroot/decision/nx/report/v9/print/ie/pdf 接口存在代码执行漏洞，攻击者可以通过构造恶意请求在目标系统上执行任意代码，可能导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/cwkiller/p/18999458
- https://help.fanruan.com/finereport/edition-view-64033-0.html
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://blog.csdn.net/lhh134/article/details/135605627
- https://cn-sec.com/archives/297038.html
- https://www.cnblogs.com/Domren/articles/19505536
- https://help.fanruan.com/finereport/edition-view-60149-57.html
