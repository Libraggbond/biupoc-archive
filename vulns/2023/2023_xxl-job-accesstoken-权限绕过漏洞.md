---
title: XXL-JOB accessToken 权限绕过漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: xuxueli
product: XXL-JOB
published: '2023-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iE1agPjRm_9t6AOzv3l-oK84Z1o2GUmABN14YJTHgjGM7jhPTQWTRiMKW5IwmytqKdDTCG1PFAy2oeQZ1htQAz0t
references:
- https://gobysec.net/updates#XXL-JOB
---

# XXL-JOB accessToken 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iE1agPjRm_9t6AOzv3l-oK84Z1o2GUmABN14YJTHgjGM7jhPTQWTRiMKW5IwmytqKdDTCG1PFAy2oeQZ1htQAz0t) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：XXL-JOB
- **收录日期**：2023-11-02
- **PoC 状态**：Not yet public

## 描述

XXL-JOB 是一款开源的分布式任务调度平台，用于实现大规模任务的调度和执行。XXL-JOB 存在默认 accessToken ，攻击者可使用 accessToken 绕过认证权限，调用 executor，执行任意代码，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#XXL-JOB
