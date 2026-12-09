---
title: 世纪信通管理系统 /theme/BlueCharm/new/sp/initLogin.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 世纪信通管理系统
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZxSDy6r6t5VI4XFwV2iqG3LxQv1vbLioVe1miQSQobruH2xBLOOJQimR1KjYIGonSsmTaIduC66Vm0oy-bFZ50CtXT-UmNPkyv1s460KEju4w0-Y2uOP67S2eKcxiRC7gMmClx6H5LNfQVA
references:
- https://ddpoc.com/DVB-2024-7049.html
- https://cn-sec.com/archives/2714771.html
- https://avd.aliyun.com/detail?id=AVD-2021-901571
- https://www.ddpoc.com/DVB-2024-7024.html
- https://cn-sec.com/archives/2711346.html
---

# 世纪信通管理系统 /theme/BlueCharm/new/sp/initLogin.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZxSDy6r6t5VI4XFwV2iqG3LxQv1vbLioVe1miQSQobruH2xBLOOJQimR1KjYIGonSsmTaIduC66Vm0oy-bFZ50CtXT-UmNPkyv1s460KEju4w0-Y2uOP67S2eKcxiRC7gMmClx6H5LNfQVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：世纪信通管理系统
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

世纪信通管理系统的 /theme/BlueCharm/new/sp/initLogin.ashx 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求，执行任意SQL语句，可能导致敏感信息泄露或系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7049.html
- https://cn-sec.com/archives/2714771.html
- https://avd.aliyun.com/detail?id=AVD-2021-901571
- https://www.ddpoc.com/DVB-2024-7024.html
- https://cn-sec.com/archives/2711346.html
