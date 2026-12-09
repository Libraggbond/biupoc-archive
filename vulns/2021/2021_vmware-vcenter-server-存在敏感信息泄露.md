---
title: VMware vCenter Server 存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9yE3GnijjiYB4YPVlOtFBPe97duONkSrYFm0NLSVsiQ_9RSIqyP2ukglH32WIoNF4j5MbeGeKHGLUkQsbntDAnmT1Uxu2Wo
references:
- https://stack.chaitin.com/vuldb/detail/5c8c42d1-f269-4828-a4a6-2a1f5a339513
---

# VMware vCenter Server 存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9yE3GnijjiYB4YPVlOtFBPe97duONkSrYFm0NLSVsiQ_9RSIqyP2ukglH32WIoNF4j5MbeGeKHGLUkQsbntDAnmT1Uxu2Wo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在信息泄露漏洞，该漏洞源于Analytics服务输出数据过多。本地用户可能获得对系统敏感信息的非法访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5c8c42d1-f269-4828-a4a6-2a1f5a339513
