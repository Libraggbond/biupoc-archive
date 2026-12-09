---
title: FasterXML jackson-databind 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: FasterXML Jackson
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qGPLH2t9YhG-LkbGVeMEn9z8aX_uViGVPSg06rxfILqgPINh3NYxGYb8NoYWM3jJ3gvRJIK2Bq6Yw3VmMU5YCeJ-ksDhVX1chBQRlA3L
references: []
---

# FasterXML jackson-databind 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qGPLH2t9YhG-LkbGVeMEn9z8aX_uViGVPSg06rxfILqgPINh3NYxGYb8NoYWM3jJ3gvRJIK2Bq6Yw3VmMU5YCeJ-ksDhVX1chBQRlA3L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：FasterXML Jackson
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

FasterXML jackson-databind是FasterXML公司的一个基于JAVA可以将XML和JSON等数据格式与JAVA对象进行转换的库。FasterXML存在远程代码执行漏洞。该漏洞是由于应用程序对特殊的类org.apache.xbean.propertyeditor.JndiConverter的调用限制不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
