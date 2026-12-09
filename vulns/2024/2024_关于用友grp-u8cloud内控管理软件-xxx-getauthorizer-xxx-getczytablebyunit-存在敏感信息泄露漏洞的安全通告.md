---
title: 关于用友GRP-U8Cloud内控管理软件(/XXX/getAuthorizer、/XXX/getCzyTableByUnit)存在敏感信息泄露漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8
published: '2024-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A3EaD9dTnpG88VXvUBdS7jB-fwryTSpZ9Tilic5LgqnexHkD0S3PtoQ5a4pB8bAvqeAdHpsZB5SrWgVczcffxIOG_Bkr8eb08RwE12IYiAE6XnXsh88DQa6kVP6WXPcZesaqXKw7CU0awoVxL5f8vAUnNMBKA29Pz10tPo4r-9BAcGOmF6U1rogMi-pEkDAjL-ENGUqGAiEpYYKi
references:
- https://www.ufida168.com/case_detail/2985.html
---

# 关于用友GRP-U8Cloud内控管理软件(/XXX/getAuthorizer、/XXX/getCzyTableByUnit)存在敏感信息泄露漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A3EaD9dTnpG88VXvUBdS7jB-fwryTSpZ9Tilic5LgqnexHkD0S3PtoQ5a4pB8bAvqeAdHpsZB5SrWgVczcffxIOG_Bkr8eb08RwE12IYiAE6XnXsh88DQa6kVP6WXPcZesaqXKw7CU0awoVxL5f8vAUnNMBKA29Pz10tPo4r-9BAcGOmF6U1rogMi-pEkDAjL-ENGUqGAiEpYYKi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8
- **收录日期**：2024-12-12
- **PoC 状态**：Not yet public

## 描述

用友政务公司获知用友GRP-U8Cloud产品接口存在敏感信息泄露的安全漏洞后，第一时间组织团队进行应急响应，分析处理漏洞问题并发布相关解决补丁，并对相关支持人员进行培训。本次漏洞利用/XXX/getAuthorizer、/XXX/getCzyTableByUnit接口，通过篡改认证信息，非法获取敏感信息，存在一定的安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/2985.html
