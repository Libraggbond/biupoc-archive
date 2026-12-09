---
title: 泛微OA HrmService SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OI5mPOzR_i0DZAIsL5741O3y676YMZsrPffsyzNIeF0cfjYEGPgVoKS9YBaWMg56En1y_eHidNkEGOM5ciQ
references:
- https://stack.chaitin.com/vuldb/detail/e4d28f59-36fa-40d1-8562-b7c1703f1cac
---

# 泛微OA HrmService SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OI5mPOzR_i0DZAIsL5741O3y676YMZsrPffsyzNIeF0cfjYEGPgVoKS9YBaWMg56En1y_eHidNkEGOM5ciQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

泛微OA存在SQL注入漏洞。该漏洞出现在 /services/HrmService 路径中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在攻击者成功利用此漏洞后，可以执行任意SQL命令，从而读取、修改或删除数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e4d28f59-36fa-40d1-8562-b7c1703f1cac
