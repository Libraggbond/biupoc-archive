---
title: VMware vCenter Server 存在跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vmware
product: VMware vCenter Server
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hfYe07vUMNizFptVuUN4T7JT_rwoiNqw9LTYLKM4O35mRV0ZQ67XAcXWgy7Xz4mXH_I-AXCF3Rf6NNVesRKmqwGlKyDTZYQ
references:
- https://stack.chaitin.com/vuldb/detail/2d07e2f1-ab65-4577-bf67-e852436daed1
---

# VMware vCenter Server 存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hfYe07vUMNizFptVuUN4T7JT_rwoiNqw9LTYLKM4O35mRV0ZQ67XAcXWgy7Xz4mXH_I-AXCF3Rf6NNVesRKmqwGlKyDTZYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：VMware vCenter Server
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

Vmware VMware vCenter Server是美国威睿（Vmware）公司的一套服务器和虚拟化管理软件。该软件提供了一个用于管理VMware vSphere环境的集中式平台，可自动实施和交付虚拟基础架构。 VMware vCenter Server 存在跨站脚本漏洞，该漏洞源于对用户提供的数据没有进行充分的清理。远程攻击者可利用该漏洞诱骗受害者遵循一个特别制作的链接，并在用户的浏览器中执行任意的HTML和脚本代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2d07e2f1-ab65-4577-bf67-e852436daed1
