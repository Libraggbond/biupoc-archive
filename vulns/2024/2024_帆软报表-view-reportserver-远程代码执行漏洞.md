---
title: 帆软报表 /view/ReportServer 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 帆软
product: 帆软FineReport报表
published: '2024-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wMTSxoCO3nphXadhhz3vMQYlo65BenTxRa6qCTyK-BmN_8xuSvHx-R8Yp09xrPPReP4_MgNoTNUwgPqFPXdgXQBq_YwuEyueich9kPZtpSiiYz8
references: []
---

# 帆软报表 /view/ReportServer 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wMTSxoCO3nphXadhhz3vMQYlo65BenTxRa6qCTyK-BmN_8xuSvHx-R8Yp09xrPPReP4_MgNoTNUwgPqFPXdgXQBq_YwuEyueich9kPZtpSiiYz8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：帆软FineReport报表
- **收录日期**：2024-07-23
- **PoC 状态**：Not yet public

## 描述

攻击者通过在HTTP GET请求中传递特殊构造的参数，利用/webroot/decision/view/ReportServer?test=接口将恶意SQL代码解码并执行，将恶意Java代码写入到数据库中，并通过导出数据库落地木马文件，从而实现远程代码执行（RCE）。该漏洞允许攻击者在目标服务器上执行任意代码，可能导致完全控制服务器、窃取敏感数据以及执行恶意操作（如植入后门、挖矿等）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
