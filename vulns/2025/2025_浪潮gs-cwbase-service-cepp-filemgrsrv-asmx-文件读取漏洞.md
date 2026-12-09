---
title: 浪潮GS /cwbase/service/cepp/FileMgrSrv.asmx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 浪潮
product: 浪潮GS
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BPsFM3l4ncBy6h6HNUL7tkwdkQE978fRcsF6txXWcnHj9nvmldhXKMH6gcU76gOgzKcHg_PZTRxivn3Ftlri4_TMKzyPkP-G6h7rvJiafnciipwa5SUXgNkvcg
references:
- https://nosec.org/m/share/5894.html
- https://nosec.org/home/detail/5894.html
- https://cn-sec.com/archives/4294684.html
---

# 浪潮GS /cwbase/service/cepp/FileMgrSrv.asmx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BPsFM3l4ncBy6h6HNUL7tkwdkQE978fRcsF6txXWcnHj9nvmldhXKMH6gcU76gOgzKcHg_PZTRxivn3Ftlri4_TMKzyPkP-G6h7rvJiafnciipwa5SUXgNkvcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：浪潮GS
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

浪潮GS是一款企业资源计划（ERP）系统，广泛应用于企业管理中。该漏洞存在于浪潮GS的/cwbase/service/cepp/FileMgrSrv.asmx接口中，攻击者可以通过发送特制的SOAP请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5894.html
- https://nosec.org/home/detail/5894.html
- https://cn-sec.com/archives/4294684.html
