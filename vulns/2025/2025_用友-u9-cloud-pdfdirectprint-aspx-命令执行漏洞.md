---
title: 用友 U9 Cloud PDFDirectPrint.aspx 命令执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友U9
published: '2025-07-14 10:10:35'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/siPyCZj0Eeyq_rzq2Tq-C_bdUrJTwRuhSILWaJsGdVDHd7vx7s2XUb24AJm2ND57zJBVAnA09yBYq1IfFg0DxMDgaeowX6Y5pcsIeWtbDFkG
references:
- https://www.ufida168.com/case_detail/4320.html
- https://www.ufida168.com/case_detail/4546.html
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0_xc
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/4781374.html
- http://www.h3c.com/cn/d_202507/2589911_30003_0.htm
- https://www.gm7.org/archives/17299
- https://www.ufida168.com/case2/147.html
---

# 用友 U9 Cloud PDFDirectPrint.aspx 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/siPyCZj0Eeyq_rzq2Tq-C_bdUrJTwRuhSILWaJsGdVDHd7vx7s2XUb24AJm2ND57zJBVAnA09yBYq1IfFg0DxMDgaeowX6Y5pcsIeWtbDFkG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友U9
- **收录日期**：2025-07-14 10:10:35
- **PoC 状态**：Not yet public

## 描述

用友 U9 Cloud PDFDirectPrint.aspx 接口存在反序列化命令执行漏洞，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4320.html
- https://www.ufida168.com/case_detail/4546.html
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0_xc
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/4781374.html
- http://www.h3c.com/cn/d_202507/2589911_30003_0.htm
- https://www.gm7.org/archives/17299
- https://www.ufida168.com/case2/147.html
