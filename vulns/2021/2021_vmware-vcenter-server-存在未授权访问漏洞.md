---
title: VMware vCenter Server 存在未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_Nz2jYcJeTcZ7VP39GtUJl6GhOC8n6GETFpFNV1hviio18LHmaPXuCdOlNBq98pGxv5aLqGBL12HbSFyNfgtxqqYIkXjYjj6lM
references:
- https://stack.chaitin.com/vuldb/detail/e7fe4a2c-67b6-45ff-ac40-56f31f5d5dc0
---

# VMware vCenter Server 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_Nz2jYcJeTcZ7VP39GtUJl6GhOC8n6GETFpFNV1hviio18LHmaPXuCdOlNBq98pGxv5aLqGBL12HbSFyNfgtxqqYIkXjYjj6lM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在授权问题漏洞，该漏洞源于对URL规范化存在缺陷。远程攻击者可利用该漏洞发送一个特制的URL，绕过认证并访问内部端点。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e7fe4a2c-67b6-45ff-ac40-56f31f5d5dc0
