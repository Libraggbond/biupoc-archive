---
title: AJ-Report数据大屏系统 verification 存在认证绕过导致远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行,认证绕过/未认证
vendor: anji-plus
product: AJ-Report
published: '2024-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yv6Pap7pmva5ppoGN799U8p5au7DCGOWLqf9uWFi8VwTPHfrxnO5sU7R7VbgxOyZ0eFqtfhhfZD1SmU6G2iv6vVa4VTh_gqzsk8wtBHVDQpaB_ZUIyT_78V8J7-tOvAB6M_wTaSqTrdw5S9zL3ujwYf5YP8
references:
- https://www.ddpoc.com/DVB-2024-7001.html
---

# AJ-Report数据大屏系统 verification 存在认证绕过导致远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yv6Pap7pmva5ppoGN799U8p5au7DCGOWLqf9uWFi8VwTPHfrxnO5sU7R7VbgxOyZ0eFqtfhhfZD1SmU6G2iv6vVa4VTh_gqzsk8wtBHVDQpaB_ZUIyT_78V8J7-tOvAB6M_wTaSqTrdw5S9zL3ujwYf5YP8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行,认证绕过/未认证
- **影响产品**：AJ-Report
- **收录日期**：2024-05-01
- **PoC 状态**：Not yet public

## 描述

西安新视窗科技有限公司的AJ-Report数据大屏系统是一个完全开源的BI（商业智能）平台。该系统支持酷炫的大屏展示，能够随时随地掌控业务动态，让每个决策都有数据支撑。AJ-Report开源数据大屏verification;swagger-ui接口存在远程命令执行漏洞，未经身份验证的远程攻击者可以利用此类漏洞执行任意命令，写入后门文件，最终可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7001.html
