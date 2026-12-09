---
title: 华天动力协同办公系统 /OAapp/WebObjects/OAapp.woa/ws/WSTraceCreate XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 华天动力
product: 华天动力协同办公系统
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T5xusPmIMGsVxjf6yya7FtfuSO1Wlx7oMR5u4El3zGiyaJCV16VpgMvxBJeDf42t7ujxzTLqW2LC7UC_Ex1_K7XzmT5F3b6w7N6Ti9iKa1i6YY3j1q-Eg4TWeCPtd2xhP-ZhEHmKNu0PJt4rv_C94h_3-rEZxGVF34rF1ctbBWhg
references:
- https://ddpoc.com/DVB-2025-10395.html
---

# 华天动力协同办公系统 /OAapp/WebObjects/OAapp.woa/ws/WSTraceCreate XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T5xusPmIMGsVxjf6yya7FtfuSO1Wlx7oMR5u4El3zGiyaJCV16VpgMvxBJeDf42t7ujxzTLqW2LC7UC_Ex1_K7XzmT5F3b6w7N6Ti9iKa1i6YY3j1q-Eg4TWeCPtd2xhP-ZhEHmKNu0PJt4rv_C94h_3-rEZxGVF34rF1ctbBWhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：华天动力协同办公系统
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

华天动力协同办公系统的 /OAapp/WebObjects/OAapp.woa/ws/WSTraceCreate 接口存在XML外部实体注入（XXE）漏洞。该接口在处理SOAP格式的XML请求时，未对XML内容进行严格的安全校验，允许攻击者注入恶意XML代码并引用外部实体。攻击者可构造包含DNSlog地址的恶意XML payload，诱导服务器解析并访问指定DNSlog服务器，通过DNSlog记录验证漏洞存在。该漏洞可能导致服务器本地敏感文件读取、内部网络探测、敏感信息泄露等严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10395.html
