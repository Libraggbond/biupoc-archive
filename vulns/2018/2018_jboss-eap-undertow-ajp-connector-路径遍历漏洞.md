---
title: Jboss EAP undertow AJP connector 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Jboss EAP
published: '2018-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JIFoosFh7B4ADQjCeohOX54syD5nXRF4_e9Pd98jYyzygvxRFugS_5L43FjMfUNBIf-YkfknFnhzOweYZXzQ0J6ToEM-RPOLlLJPSw
references: []
---

# Jboss EAP undertow AJP connector 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JIFoosFh7B4ADQjCeohOX54syD5nXRF4_e9Pd98jYyzygvxRFugS_5L43FjMfUNBIf-YkfknFnhzOweYZXzQ0J6ToEM-RPOLlLJPSw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Jboss EAP
- **收录日期**：2018-01-25
- **PoC 状态**：Not yet public

## 描述

Jboss EAP（企业应用平台）是J2EE应用的中间件平台。undertow是其中的一个用Java编写的Web服务器。AJP connector是其中的一个AJP（定向包协议）连接器。 Jboss EAP 7.1.0.GA版本中undertow的AJP connector存在安全漏洞，该漏洞源于程序没有使用ALLOW_ENCODED_SLASH选项。攻击者可利用该漏洞获取本地任意文件的信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
