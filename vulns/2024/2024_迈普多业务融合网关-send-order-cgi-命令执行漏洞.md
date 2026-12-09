---
title: 迈普多业务融合网关 /send_order.cgi 命令执行漏洞
cve: ''
severity: 严重
type: HW-2024,代码执行
vendor: ''
product: 迈普多业务融合网关
published: '2024-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yF3fPPwB9luYEFw08SnSYCa2VmcQSSh2MY_1NnIpVDjnFWB5V8OsgiwD-q_LthyU9oGwg7jmc5r672hyVCiAc-8RcsjEq7gcf8D1wpF0fwYR7xdgKYo9cl0
references:
- https://gobysec.net/updates#Maipu
---

# 迈普多业务融合网关 /send_order.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yF3fPPwB9luYEFw08SnSYCa2VmcQSSh2MY_1NnIpVDjnFWB5V8OsgiwD-q_LthyU9oGwg7jmc5r672hyVCiAc-8RcsjEq7gcf8D1wpF0fwYR7xdgKYo9cl0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2024,代码执行
- **影响产品**：迈普多业务融合网关
- **收录日期**：2024-07-31
- **PoC 状态**：Not yet public

## 描述

迈普多业务融合网关是迈普通信技术股份自主研发的多业务无线融合网关，拥有融合网关功能、精准流控、上网行为管理、智能选路…等强大功能，并支持对接迈普云平台，实现远程运维和集中管理，很好的满足了医疗/教育等场景要求的全面一体化的网络需求。迈普多业务融合网关 send_order.cgi 接口处存在命令执行漏洞，未经身份验证的远程攻击者可利用此漏洞执行任意系统指令，从而获取服务器shell权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Maipu
