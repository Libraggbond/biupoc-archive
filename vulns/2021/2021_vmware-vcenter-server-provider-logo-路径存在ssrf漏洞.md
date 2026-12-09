---
title: VMware vCenter Server /provider-logo 路径存在SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: vmware
product: VMware vCenter Server
published: '2021-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/deYUsDvYa2_IGm-dZKM-InUyJDRIK5bfFH0N1Rq_YeB-VXvOrhfa16ZpEwNXNtzniqIAcDyaMqFpwnFY602c2qjFMKXI8gi9qhgMb0rKSiMLRCM
references:
- https://stack.chaitin.com/vuldb/detail/a3e18a5b-3a47-47c1-99ac-8c05644bf7cb
---

# VMware vCenter Server /provider-logo 路径存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/deYUsDvYa2_IGm-dZKM-InUyJDRIK5bfFH0N1Rq_YeB-VXvOrhfa16ZpEwNXNtzniqIAcDyaMqFpwnFY602c2qjFMKXI8gi9qhgMb0rKSiMLRCM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-05-26
- **PoC 状态**：Not yet public

## 描述

VMware vCenter Server提供了一个可伸缩，可扩展的平台，为虚拟化管理基础平台。VMware vCenter Server（以前称为VMware VirtualCenter），可集中管理VMware vSphere环境，与其他管理平台相比，极大地提高了IT管理员对虚拟环境的控制。已知在vCenter 7.x 版本，特定路径下，存在一个未经校验的外部可控参数，可直接传入任意路径并返回具体内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a3e18a5b-3a47-47c1-99ac-8c05644bf7cb
