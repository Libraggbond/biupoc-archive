---
title: 用友NC Cloud系统 IBapIOService存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gcFsjuRbs0kotMBmKezjsWF422hFA-Flj833Knb1c3dFDt4v9L_VTl6s7HlZ0hgV2hTtf9VB7v9LHhWC-Y-dNmgx99q98UT25hexx36PSmGFZA
references:
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://cn-sec.com/archives/2577035.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
---

# 用友NC Cloud系统 IBapIOService存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gcFsjuRbs0kotMBmKezjsWF422hFA-Flj833Knb1c3dFDt4v9L_VTl6s7HlZ0hgV2hTtf9VB7v9LHhWC-Y-dNmgx99q98UT25hexx36PSmGFZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-06-07
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud系统 IBapIOService存在SQL注入漏洞，未授权的攻击者可以通过此漏洞获取数据库权限，进一步利用可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://cn-sec.com/archives/2577035.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
