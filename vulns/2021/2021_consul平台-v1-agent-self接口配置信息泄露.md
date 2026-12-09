---
title: Consul平台 /v1/agent/self接口配置信息泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Consul
published: '2021-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rf8gwtUXqqIs4FO-nfkduRQCYfiUo6A_hZtx9Ajix_wzcoi0U5xrH0icwRCLYjJkPADFQScEe7u1O-V3AOKI5hMvkxT6bGLYdpqTy-Gk
references:
- https://www.ddpoc.com/DVB-2021-3006.html
---

# Consul平台 /v1/agent/self接口配置信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rf8gwtUXqqIs4FO-nfkduRQCYfiUo6A_hZtx9Ajix_wzcoi0U5xrH0icwRCLYjJkPADFQScEe7u1O-V3AOKI5hMvkxT6bGLYdpqTy-Gk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Consul
- **收录日期**：2021-11-15
- **PoC 状态**：Not yet public

## 描述

Consul是HashiCorp公司推出的开源工具，Consul由Go语言开发，部署起来非常容易，Consul是分布式的、高可用的、可横向扩展的用于实现分布式系统的服务发现与配置。Consul平台存在接口配置信息泄露，可泄露各种服务器IP、配置信息，有可能会导致命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3006.html
