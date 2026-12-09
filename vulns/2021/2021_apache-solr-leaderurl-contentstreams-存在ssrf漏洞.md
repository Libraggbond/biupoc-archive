---
title: Apache Solr leaderUrl ContentStreams 存在SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: apache
product: Apache Solr
published: '2021-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WnnG7Gr207b8joSmviMdGntamFzAf8EV547BikZMLXlPqd7tddQaBBKExmO2rSSg6kg4uQyOPd_CVBmwfZcHHh8tRWiEuiNUxPbjdB1C
references:
- https://stack.chaitin.com/vuldb/detail/ad768522-6273-4ab2-9e28-d5723890e3ed
---

# Apache Solr leaderUrl ContentStreams 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WnnG7Gr207b8joSmviMdGntamFzAf8EV547BikZMLXlPqd7tddQaBBKExmO2rSSg6kg4uQyOPd_CVBmwfZcHHh8tRWiEuiNUxPbjdB1C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：Apache Solr
- **收录日期**：2021-04-13
- **PoC 状态**：Not yet public

## 描述

Apache Solr 的某些功能存在参数过滤不严格，在 Apache Solr 未开启认证的情况下，攻击者可直接构造特定请求造成 SSRF 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ad768522-6273-4ab2-9e28-d5723890e3ed
