---
title: 泛微-Ecology10 getFieldValueFun SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微Ecology10
published: '2026-07-29 16:38:43'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EnT_p9UXYirncFungbnKoAnbIg25nexd0OlFbEF8npFi8KYBmQvVckaSGdaXgy3D0W7jBWAp-6EXD4BJeAzOPnwK6cyAT73ZYsruag
references:
- https://stack.chaitin.com/vuldb/detail/bb1422dc-f63a-45a6-a295-7c86f550a4bd
---

# 泛微-Ecology10 getFieldValueFun SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EnT_p9UXYirncFungbnKoAnbIg25nexd0OlFbEF8npFi8KYBmQvVckaSGdaXgy3D0W7jBWAp-6EXD4BJeAzOPnwK6cyAT73ZYsruag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微Ecology10
- **收录日期**：2026-07-29 16:38:43
- **PoC 状态**：Not yet public

## 描述

泛微Ecology10的 getFieldValueFun接口存在SQL注入漏洞。该接口对用户输入参数缺乏有效过滤，远程攻击者无需认证即可通过构造恶意SQL语句拼接至数据库查询，窃取敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/bb1422dc-f63a-45a6-a295-7c86f550a4bd
