---
title: Caucho Resin viewfile-远程文件读取
cve: ''
severity: 低危
type: 任意文件读取
vendor: ''
product: Resin
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/no3ixagZA9JprUQVeNgqCIKekcRTZgDB3ez96nPylth5c8gmPTtyyy8yb7ek88mkKXK8kLuoxKuBJ0lyl83tcEKIbA
references:
- https://www.ddpoc.com/DVB-2021-1860.html
---

# Caucho Resin viewfile-远程文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/no3ixagZA9JprUQVeNgqCIKekcRTZgDB3ez96nPylth5c8gmPTtyyy8yb7ek88mkKXK8kLuoxKuBJ0lyl83tcEKIbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：Resin
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Caucho Resin viewfile 【涉及版本】3.0.10-3.0.18 【漏洞描述】Resin的某个CGI程序实现上存在输入验证漏洞，远程攻击者可能利用此漏洞读取Web主目录下的任意文件，包括JSP源码或类文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1860.html
