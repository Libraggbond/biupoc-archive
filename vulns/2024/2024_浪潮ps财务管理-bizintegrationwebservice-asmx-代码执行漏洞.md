---
title: 浪潮PS财务管理 bizintegrationwebservice.asmx 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,HW-2024
vendor: 浪潮
product: 浪潮PS财务管理
published: '2024-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HDvSVG_vlN0gWEScrFsqhgFx_8GMU8oRcE4TH2GoDevh8l7A4euKX823jHd2gly5BZvjEEKhi6N3lxkh743L0K5wRvX4-8vQgvlloe0hlzYwcah0t3RBdVcJOUhlmFgI
references:
- https://gobysec.net/updates#Inspur-PS
---

# 浪潮PS财务管理 bizintegrationwebservice.asmx 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HDvSVG_vlN0gWEScrFsqhgFx_8GMU8oRcE4TH2GoDevh8l7A4euKX823jHd2gly5BZvjEEKhi6N3lxkh743L0K5wRvX4-8vQgvlloe0hlzYwcah0t3RBdVcJOUhlmFgI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,HW-2024
- **影响产品**：浪潮PS财务管理
- **收录日期**：2024-07-24
- **PoC 状态**：Not yet public

## 描述

浪潮PS财务管理解决方案包括总账管理、固定资产、票据打印、票据管理、成本核算、资金计息、网上报销等财务会计部分，报表管理、报表汇总、财务分析、现金流量等分析报告等系统。各系统及子系统之间可以组合使用，也可以单独使用，满足不同企业的需求，提升企业财务管理的水平。浪潮PS财务管理系统存在代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Inspur-PS
