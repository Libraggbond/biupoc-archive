---
title: Sybase M-Business Anywhere agd.exe username参数远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Sybase M-Business Anywhere
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rup2NRKa7fQqDs5sLiCMLkfmkjXLsgdT2ehRGA-hgwBr0kLaUN32D31OHbgRmYoLyp-r3eRPhmtIwXss6gFmgJHSKK6_q1ngjfesJJB-EomRVNPiL0LJF0PsOOmgJg_g0geuyg
references:
- https://www.zerodayinitiative.com/advisories/ZDI-11-156/
- https://seclists.org/fulldisclosure/2011/May/208
- https://seclists.org/bugtraq/2011/May/71
- https://www.zerodayinitiative.com/advisories/ZDI-11-155/
- https://aluigi.altervista.org/adv.htm
- https://www.cnvd.org.cn/patchInfo/show/3813
---

# Sybase M-Business Anywhere agd.exe username参数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rup2NRKa7fQqDs5sLiCMLkfmkjXLsgdT2ehRGA-hgwBr0kLaUN32D31OHbgRmYoLyp-r3eRPhmtIwXss6gFmgJHSKK6_q1ngjfesJJB-EomRVNPiL0LJF0PsOOmgJg_g0geuyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Sybase M-Business Anywhere
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Sybase M-Business Anywhere中存在远程代码执行漏洞。该漏洞是由于agsync.dll在监听端口80和443（HTTPS）上的SOAP和sync（HTTP）请求时产生的错误导致的。在处理提供的username参数时，程序没有正确验证字符串的长度，用户提供的数据会被复制到静态大小的堆缓冲区上。远程攻击者可以利用该漏洞向agd.exe进程注入任意代码，该进程默认运行在SYSTEM环境下。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-11-156/
- https://seclists.org/fulldisclosure/2011/May/208
- https://seclists.org/bugtraq/2011/May/71
- https://www.zerodayinitiative.com/advisories/ZDI-11-155/
- https://aluigi.altervista.org/adv.htm
- https://www.cnvd.org.cn/patchInfo/show/3813
