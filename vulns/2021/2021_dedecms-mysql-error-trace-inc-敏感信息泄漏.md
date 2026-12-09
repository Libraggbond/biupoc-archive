---
title: DedeCms mysql_error_trace.inc-敏感信息泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: dedecms
product: DedeCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E7C9-GBX9TX1INYL6giVwWPY0xr6uVr12a1LJgwfmYJ-sobEHSvi8iCrR_4z5e_ay5QBc58icYlWevmOXAbaWbafJR6egzI_0g
references:
- https://www.ddpoc.com/DVB-2021-196.html
---

# DedeCms mysql_error_trace.inc-敏感信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E7C9-GBX9TX1INYL6giVwWPY0xr6uVr12a1LJgwfmYJ-sobEHSvi8iCrR_4z5e_ay5QBc58icYlWevmOXAbaWbafJR6egzI_0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：DedeCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】DedeCms 【漏洞描述】DedeCms在data目录下有个错误日志文件-mysql_error_trace.inc。此文件是用来存储mysql的错误日志，错误日志中经常会出现敏感信息，例如：后台目录、账户信息等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-196.html
