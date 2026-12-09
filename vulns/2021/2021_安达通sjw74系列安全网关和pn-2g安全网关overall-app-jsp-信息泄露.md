---
title: 安达通SJW74系列安全网关和PN-2G安全网关Overall_app.jsp-信息泄露
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: 安达通SJW74系列安全网关PN-2G安全网关
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jbnIRpr73dmYiSIgZf8Tll6AZT0z3n_lka52dwiMl8GMeDqRvvmgwRKWwP6DU_aGaPENTAhH4EP-7U66iZCNrc0zyyXUw9vPMvD83RNojne4abBpQnlACGBRu1lCPPvh6gQ
references:
- https://www.ddpoc.com/DVB-2021-787.html
---

# 安达通SJW74系列安全网关和PN-2G安全网关Overall_app.jsp-信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jbnIRpr73dmYiSIgZf8Tll6AZT0z3n_lka52dwiMl8GMeDqRvvmgwRKWwP6DU_aGaPENTAhH4EP-7U66iZCNrc0zyyXUw9vPMvD83RNojne4abBpQnlACGBRu1lCPPvh6gQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：安达通SJW74系列安全网关PN-2G安全网关
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】安达通SJW74系列安全网关和PN-2G安全网关 【漏洞描述】该系统stat/Overall_app.jsp文件中,禁用js可造成敏感信息泄露；因为页面采用的js加载请求服务，对身份进行了简单的验证 ，可以绕过。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-787.html
