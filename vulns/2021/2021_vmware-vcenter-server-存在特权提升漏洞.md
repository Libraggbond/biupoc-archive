---
title: VMware vCenter Server 存在特权提升漏洞
cve: ''
severity: 中危
type: 鉴权绕过
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y17ZH24op3V8KmfdhnOphsRRKkcRWIfgYknQpUT4u1HXXDhUQQiCLlEd7W8Y6ca2R6GH4A8mQaTKe3cgrJQwwZIiXMugSMk
references:
- https://stack.chaitin.com/vuldb/detail/705fe2dd-3d56-4347-aca2-fa8e84c74f71
---

# VMware vCenter Server 存在特权提升漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y17ZH24op3V8KmfdhnOphsRRKkcRWIfgYknQpUT4u1HXXDhUQQiCLlEd7W8Y6ca2R6GH4A8mQaTKe3cgrJQwwZIiXMugSMk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在安全漏洞，该漏洞源于系统设置的文件和文件夹默认权限不正确。本地用户在vCenter Server一体机中可以将访问权限提升为root权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/705fe2dd-3d56-4347-aca2-fa8e84c74f71
