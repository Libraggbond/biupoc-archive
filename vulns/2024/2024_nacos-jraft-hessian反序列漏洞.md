---
title: Nacos Jraft Hessian反序列漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: alibaba
product: Nacos
published: '2024-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oVU4Nq7fPAa2oyrJREo1g2mE2dJnuwtukQj-QCxN2gDodhBuBuwZRsOPDN6BEInVM2A4koyGE5ZinDI
references:
- https://www.ddpoc.com/DVB-2024-6873.html
---

# Nacos Jraft Hessian反序列漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oVU4Nq7fPAa2oyrJREo1g2mE2dJnuwtukQj-QCxN2gDodhBuBuwZRsOPDN6BEInVM2A4koyGE5ZinDI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Nacos
- **收录日期**：2024-04-23
- **PoC 状态**：Not yet public

## 描述

Nacos是Dynamic Naming and ConfigurationService的首字母简称，一个更易于构建云原生应用的动态服务发现，配置管理和服务管理平台。 Nacos JraftHessian存在反序列漏洞，攻击者可利用该漏洞远程执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6873.html
