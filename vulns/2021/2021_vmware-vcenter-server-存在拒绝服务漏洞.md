---
title: VMware vCenter Server 存在拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qOT71rGtqjl7ev8oYYosGD8uWbJfHSIaJRRK8Bli3JxcRdXBJQqFRePCVVEOa0JK9_Lzb4agx2zWqGXNwiKqE2GUrlPjYAE
references:
- https://stack.chaitin.com/vuldb/detail/532803c9-c04b-4f02-9885-e7cf5ce0ac62
---

# VMware vCenter Server 存在拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qOT71rGtqjl7ev8oYYosGD8uWbJfHSIaJRRK8Bli3JxcRdXBJQqFRePCVVEOa0JK9_Lzb4agx2zWqGXNwiKqE2GUrlPjYAE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在资源管理错误漏洞，该漏洞源于应用程序不能正确控制VPXD (Virtual Provisioning X Daemon)服务内部资源的消耗。远程攻击者可利用该漏洞向端口443 TCP发送一个特别制作的HTTP请求，并消耗所有可用的内存资源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/532803c9-c04b-4f02-9885-e7cf5ce0ac62
