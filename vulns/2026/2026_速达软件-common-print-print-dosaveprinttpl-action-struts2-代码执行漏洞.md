---
title: 速达软件 /common/print/print!doSavePrintTpl.action Struts2 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 速达软件
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rb9fYi5Jl87PgycrRZMBEI-dmuBKmItOI8cd50DeTOp4a_Bu2Ssp_AFqQMCJi73X_sSk2btP8uRWTSy3ppcgqX4MGEdlE_l0LlMTjr0d663dvaWFuyo0miA6vRpsZvD3hKYrG48
references:
- https://gobysec.net/updates#
---

# 速达软件 /common/print/print!doSavePrintTpl.action Struts2 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rb9fYi5Jl87PgycrRZMBEI-dmuBKmItOI8cd50DeTOp4a_Bu2Ssp_AFqQMCJi73X_sSk2btP8uRWTSy3ppcgqX4MGEdlE_l0LlMTjr0d663dvaWFuyo0miA6vRpsZvD3hKYrG48) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：速达软件
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

速达软件是速达软件技术（广州）有限公司推出的企业管理软件产品，涵盖进销存管理、财务管理、客户关系管理等核心业务模块，广泛应用于中小企业的数字化管理。该产品使用Struts2开发框架，存在远程代码执行漏洞，攻击者可通过该接口执行任意系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
