---
title: Jeecg Boot JimuReport testConnection 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: jeecg
product: Jeecg Boot JimuReport
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YZsPhfb-6ExLf0fnDomMr9igIDldhxtPHQubmpcLD9Wn3vTymWejAD_5qdnP_AHAM3_5PZiYtElUrC-cUaCSD7j4a0yhs1OrrGM0Oxr1wIbfS9JRgkKG2A
references:
- https://gobysec.net/updates#Jeecg
---

# Jeecg Boot JimuReport testConnection 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YZsPhfb-6ExLf0fnDomMr9igIDldhxtPHQubmpcLD9Wn3vTymWejAD_5qdnP_AHAM3_5PZiYtElUrC-cUaCSD7j4a0yhs1OrrGM0Oxr1wIbfS9JRgkKG2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：Jeecg Boot JimuReport
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是一款开源的的低代码开发平台，积木报表是其中的低代码报表组件。JeecgBoot 的 jeecg-boot/jmreport/testConnection 未进行身份验证，并且未对 dbUrl 参数进行限制，当应用端存在H2数据库驱动依赖时，攻击者发送包含恶意 dbUrl 参数的 http 请求远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Jeecg
