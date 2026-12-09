---
title: 畅捷通T+ AccountAssociationEditListController 反序列化命令执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 畅捷通T+
published: '2025-07-31 15:38:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uOGrs3ARUOsgBWIEHHFLnRqlR0jwlS72nP-jK4-sYzkbVXa76za_JSBVFigxEWIW0Hsqfv1b_jQMoFibVP2_HIN-eeotO0s0DkHNrjpa07cUMr5693kwgmyym4Ws6VMylE_ELMOUcLdM4A
references:
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0_xc
- https://nosec.org/m/share/5909.html
- https://www.xtcaq.com/nd.jsp?id=9467
---

# 畅捷通T+ AccountAssociationEditListController 反序列化命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uOGrs3ARUOsgBWIEHHFLnRqlR0jwlS72nP-jK4-sYzkbVXa76za_JSBVFigxEWIW0Hsqfv1b_jQMoFibVP2_HIN-eeotO0s0DkHNrjpa07cUMr5693kwgmyym4Ws6VMylE_ELMOUcLdM4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：畅捷通T+
- **收录日期**：2025-07-31 15:38:37
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0_xc
- https://nosec.org/m/share/5909.html
- https://www.xtcaq.com/nd.jsp?id=9467
