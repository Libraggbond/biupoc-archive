---
title: Array Networks APV 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行,代码注入
vendor: ''
product: Array Networks APV
published: '2024-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-uDlU0LMNwnzuQM4HgsLVz8bAWwA2spNul_q6f0Zt-2XqjY17l3CFECrfVXw4iKlSXV7p20BlmtpD4CifXCzCCKUVXVM6Q
references: []
---

# Array Networks APV 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-uDlU0LMNwnzuQM4HgsLVz8bAWwA2spNul_q6f0Zt-2XqjY17l3CFECrfVXw4iKlSXV7p20BlmtpD4CifXCzCCKUVXVM6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行,代码注入
- **影响产品**：Array Networks APV
- **收录日期**：2024-09-03
- **PoC 状态**：Not yet public

## 描述

ArrayNetworks是一家专注于提升资源和应用可用性、响应速度、安全性及访问便利性的公司，致力于提高移动用户的生产效率。然而，该公司的一款Web应用存在一个严重的安全漏洞：输入未经过有效过滤，导致系统命令拼接执行。这个漏洞允许攻击者通过构造恶意请求，实现远程代码执行，从而控制服务器。具体来说，Array NetworksAPV存在的远程代码执行漏洞具有极低的利用难度。攻击者可以在未登录的情况下直接发送恶意请求包来触发漏洞，这使得漏洞容易被蠕虫或黑客组织大规模利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
