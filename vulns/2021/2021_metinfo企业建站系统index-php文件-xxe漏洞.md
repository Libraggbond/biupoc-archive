---
title: Metinfo企业建站系统index.php文件-XXE漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SBGIA5hi1Nzud-MGV9Z8BiDNkJJ-kvf0na9_4U7JOSkg_m5O2HrRrF5tdLFn9cuzJ2O0ibqvR_tV0YY_Wx8QheQpBT6ZAMkYMRuGsdE
references:
- https://www.ddpoc.com/DVB-2021-1273.html
---

# Metinfo企业建站系统index.php文件-XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SBGIA5hi1Nzud-MGV9Z8BiDNkJJ-kvf0na9_4U7JOSkg_m5O2HrRrF5tdLFn9cuzJ2O0ibqvR_tV0YY_Wx8QheQpBT6ZAMkYMRuGsdE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Metinfo企业建站系统 【涉及版本】v6.1.0 【漏洞描述】XXE是XML外部实体注入。当允许引用外部实体时，通过构造恶意内容，可导致读取任意文件、执行系统命令、探测内网端口、攻击内网网站等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1273.html
