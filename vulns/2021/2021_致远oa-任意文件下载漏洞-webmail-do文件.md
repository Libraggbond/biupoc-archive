---
title: 致远OA 任意文件下载漏洞（webmail.do文件）
cve: ''
severity: 高危
type: 任意文件读取
vendor: 致远
product: 致远OA
published: '2021-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VtTLRD0DVvva75e9L_uMI26P3HpFMEM5viWi7anRHgmN9PXJq11hhi86LG7SMnKxhZbG27XE0ETQ9ieymOq3YHEycidgHhK72bZtEpxV
references:
- https://www.ddpoc.com/DVB-2021-2280.html
---

# 致远OA 任意文件下载漏洞（webmail.do文件）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VtTLRD0DVvva75e9L_uMI26P3HpFMEM5viWi7anRHgmN9PXJq11hhi86LG7SMnKxhZbG27XE0ETQ9ieymOq3YHEycidgHhK72bZtEpxV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：致远OA
- **收录日期**：2021-01-25
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】致远OA 【涉及版本】致远OA A6-V5、A8-V5【漏洞描述】致远OA是北京致远互联软件股份有限公司研发一款办公系统。该漏洞是由于致远OA的/seeyon/webmail.do页面中的filePath参数过滤不严，导致攻击者可以读取系统敏感文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2280.html
