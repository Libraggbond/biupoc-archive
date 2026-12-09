---
title: Smartbi 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: smartbi
product: Smartbi
published: '2023-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ztOVBxBYdWuyQ50s8wHhlp4mPLQbfc9fBuUsIXLyRngpFYyMiSOoFyrPYYpOlhANhEUFYXAQiKi-CUw
references:
- https://www.ddpoc.com/DVB-2023-4671.html
---

# Smartbi 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ztOVBxBYdWuyQ50s8wHhlp4mPLQbfc9fBuUsIXLyRngpFYyMiSOoFyrPYYpOlhANhEUFYXAQiKi-CUw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Smartbi
- **收录日期**：2023-07-06
- **PoC 状态**：Not yet public

## 描述

Smartbi是广州思迈特软件有限公司旗下的商业智能BI和数据分析品牌。martbi在远程未授权身份认证的情况下，可在绕过用户身份认证机制后未授权访问windowsunloging接口，且该接口存在反序列化远程代码执行漏洞随后可使用获取的身份凭证调用后台接口最终导致代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4671.html
