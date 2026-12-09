---
title: XXL-JOB 存在SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: xuxueli
product: XXL-JOB
published: '2022-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u5lxVFqA7aP6Uqq5kK2etw8WJD7pBfXRCdyJdCJHVg2ApLkuFrJFMY1yNGsA3zZZuQ
references:
- https://stack.chaitin.com/vuldb/detail/3128cbce-4db7-478d-894f-8e88149f09ff
---

# XXL-JOB 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u5lxVFqA7aP6Uqq5kK2etw8WJD7pBfXRCdyJdCJHVg2ApLkuFrJFMY1yNGsA3zZZuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：XXL-JOB
- **收录日期**：2022-11-18
- **PoC 状态**：Not yet public

## 描述

XXL-JOB 是一个分布式任务调度平台，用于定时执行和管理任务。 XXL-JOB v2.3.1之前版本 /admin/controller/JobLogController.java 存在服务器端请求伪造。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3128cbce-4db7-478d-894f-8e88149f09ff
