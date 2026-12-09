---
title: Alibaba Sentinel 控制台未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: hashicorp
product: Alibaba Sentinel
published: '2021-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9e_yyruWQcC2AEXLu_IBPOPQ3YuGhMtBCvMLQYOs0HLDi3420VT_40nqo6wPf4hpGT44HskI8c46X2rpeXpEIq634IU
references:
- https://www.ddpoc.com/DVB-2021-3145.html
---

# Alibaba Sentinel 控制台未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9e_yyruWQcC2AEXLu_IBPOPQ3YuGhMtBCvMLQYOs0HLDi3420VT_40nqo6wPf4hpGT44HskI8c46X2rpeXpEIq634IU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Alibaba Sentinel
- **收录日期**：2021-12-20
- **PoC 状态**：Not yet public

## 描述

Alibaba Sentinel是面向分布式服务架构的流量控制组件，主要以流量为切入点，从流量控制、熔断降级、系统自适应保护等多个维度来帮助您保障微服务的稳定性。Sentinel控制台未经身份验证的用户可以公开访问。导致泄露节点端信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3145.html
