---
title: VMware vCenter Server 存在远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aBbBbNfjXvDG2CcrJAA7k39z4KqJR8Ocb1ZOGzsyeBC1M0brVz8XjSnLC46jp9AMGRcBIFnvxEYBNRtXjfHPquN9eNwq4sDOHKSqPHw
references:
- https://stack.chaitin.com/vuldb/detail/a2aa1a1c-737a-4857-940f-1af837082fae
---

# VMware vCenter Server 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aBbBbNfjXvDG2CcrJAA7k39z4KqJR8Ocb1ZOGzsyeBC1M0brVz8XjSnLC46jp9AMGRcBIFnvxEYBNRtXjfHPquN9eNwq4sDOHKSqPHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在代码注入漏洞，该漏洞源于VAMI(虚拟设备管理基础设施)中的输入验证不正确。通过身份验证的远程VAMI用户可以向5480端口发送一个特别设计的请求，并在目标系统上执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a2aa1a1c-737a-4857-940f-1af837082fae
