---
title: xxl-job api未授权Hessian2反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: xuxueli
product: xxl-job
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bmeGNM7B54WMYRyEZsi294misJV9CtpLUBQ4oyvX7AHF6m6kEDYp3WsBG8VYym8H9EqGbnxzy6CuZeQNuHpPlLpC5M80Lvx9aw
references:
- https://www.ddpoc.com/DVB-2024-7279.html
---

# xxl-job api未授权Hessian2反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bmeGNM7B54WMYRyEZsi294misJV9CtpLUBQ4oyvX7AHF6m6kEDYp3WsBG8VYym8H9EqGbnxzy6CuZeQNuHpPlLpC5M80Lvx9aw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：xxl-job
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

XXL-JOB是一款开源的分布式任务调度平台，用于实现大规模任务的调度和执行。XXL-JOB在2.0.2及以下版本中的接口存在未授权访问漏洞，该接口会进行Hessian2反序列化操作，导致存在Hessian2反序列化漏洞从而RCE。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7279.html
