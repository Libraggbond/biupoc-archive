---
title: 关于用友GRP-U8内控管理软件WSDL接口(或services/xx)存在信息泄露漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8
published: '2025-02-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yhz532JaEfrsOADd29YoSGSwLvzvnBBGlnxCbcm-zj-e3A4pm4PCvQSKff7qHe0N4nYSr2WGdArkUE0i1wg2ovH-CM3NsQrdn9DSSZtl2t002-zQ020FrgXEO3O1n4F73Bas_tIxUwesM1mL1VhbQoBNBVdiid-Cyh39_D9vgjI
references:
- https://www.ufida168.com/case_detail/2979.html
- https://cn-sec.com/archives/2522342.html
- https://cn-sec.com/archives/2398445.html
---

# 关于用友GRP-U8内控管理软件WSDL接口(或services/xx)存在信息泄露漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yhz532JaEfrsOADd29YoSGSwLvzvnBBGlnxCbcm-zj-e3A4pm4PCvQSKff7qHe0N4nYSr2WGdArkUE0i1wg2ovH-CM3NsQrdn9DSSZtl2t002-zQ020FrgXEO3O1n4F73Bas_tIxUwesM1mL1VhbQoBNBVdiid-Cyh39_D9vgjI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8
- **收录日期**：2025-02-17
- **PoC 状态**：Not yet public

## 描述

用友政务公司获知用友GRP-U8内控管理软件WSDL接口信息泄露漏洞后，第一时间组织团队进行应急响应，分析处理漏洞问题并发布相关解决补丁，并对相关支持人员进行培训。本次漏洞表现1主要是在服务地址拼接/services/xxx路径后，所有wsdl接口均能未授权访问，存在一定的安全隐患;表现2是StudentWebService存在SSRF漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/2979.html
- https://cn-sec.com/archives/2522342.html
- https://cn-sec.com/archives/2398445.html
