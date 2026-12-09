---
title: VMware vCenter Server API 接口存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e6c8ZGnjvRpU_JGzZ1wBJxlHIdrt5SNxiAJTVt-P6OCLU6Ot5e0nXzPEJgcbwWHwYqqDhfrX2WqhjeW95hFy-0-5nuccHAoK9lq_SEos
references:
- https://stack.chaitin.com/vuldb/detail/cce704c9-96be-429e-9caa-592f8f5028e2
---

# VMware vCenter Server API 接口存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e6c8ZGnjvRpU_JGzZ1wBJxlHIdrt5SNxiAJTVt-P6OCLU6Ot5e0nXzPEJgcbwWHwYqqDhfrX2WqhjeW95hFy-0-5nuccHAoK9lq_SEos) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server是美国威睿（VMware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在访问控制错误漏洞，该漏洞源于缺少对设备管理API的身份验证。远程未经身份验证的攻击者可利用该漏洞访问443端口，从而访问系统上的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/cce704c9-96be-429e-9caa-592f8f5028e2
