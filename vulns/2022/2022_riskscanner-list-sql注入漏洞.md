---
title: Riskscanner list SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Riskscanner list
published: '2022-01-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wMMUdLFKsL9ZMlkdtY-m3kXIG-h9jSFhnBW5FRb_CzKu11LIYmeTJW0Y7ODEo2_8-BABSxIz1kDn
references:
- https://www.ddpoc.com/DVB-2022-3203.html
---

# Riskscanner list SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wMMUdLFKsL9ZMlkdtY-m3kXIG-h9jSFhnBW5FRb_CzKu11LIYmeTJW0Y7ODEo2_8-BABSxIz1kDn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Riskscanner list
- **收录日期**：2022-01-04
- **PoC 状态**：Not yet public

## 描述

RiskScanner 是开源的多云安全合规扫描平台，基于Cloud Custodian 和Nuclei引擎，实现对主流公(私)有云资源的安全合规扫描和漏洞扫描。Riskscanner list接口存在SQL注入漏洞，通过漏洞可获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3203.html
