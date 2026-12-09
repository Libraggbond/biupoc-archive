---
title: LibreHealth EHR SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: LibreHealth EHR
published: '2022-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9nK1SCgua-7eDL5whp0-fpHgJI84QZZI7UEQUagOsBdbG0F6Ql9T0xdBnrlQvqJD_CaIQUUiajs
references: []
---

# LibreHealth EHR SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9nK1SCgua-7eDL5whp0-fpHgJI84QZZI7UEQUagOsBdbG0F6Ql9T0xdBnrlQvqJD_CaIQUUiajs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：LibreHealth EHR
- **收录日期**：2022-05-09
- **PoC 状态**：Not yet public

## 描述

LibreHealth EHR是一个以临床为中心的电子健康记录 (EHR) 系统，其设计既易于开箱即用使用，也可定制用于各种医疗保健环境。 LibreHealth EHR 2.0.0存在SQL注入漏洞，该漏洞源于nterfaceilling ew_payment.php缺少对于GET参数payment_id的过滤转义。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
