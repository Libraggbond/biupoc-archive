---
title: IBM BladeCenter SAS Connectivity Module和SAS RAID Module 拒绝服务漏洞
cve: ''
severity: 高危
type: 拒绝服务
vendor: ''
product: IBM BladeCenter
published: '2015-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XWL1zGF7Dpqw7LDwIT0qIXNRjj7DI5MoX7Yu-7hDHapOpKfMVUKewxGEiqBeNQYybbP6ZPifcI5hLgkXVpQ15Cqi74JHVRz-_vA55tfsdkPvLsnJsS4kXLT2CmMiDA
references: []
---

# IBM BladeCenter SAS Connectivity Module和SAS RAID Module 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XWL1zGF7Dpqw7LDwIT0qIXNRjj7DI5MoX7Yu-7hDHapOpKfMVUKewxGEiqBeNQYybbP6ZPifcI5hLgkXVpQ15Cqi74JHVRz-_vA55tfsdkPvLsnJsS4kXLT2CmMiDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：拒绝服务
- **影响产品**：IBM BladeCenter
- **收录日期**：2015-01-17
- **PoC 状态**：Not yet public

## 描述

IBM BladeCenter SAS Connectivity Module（NSSM）和SAS RAID Module（RSSM）都是美国IBM公司的用于BladeCenter系统级刀片服务器中的模块。NSSM是SAS普通连接模块；RSSM是SAS RAID控制交换模块。 IBM BladeCenter NSSM和RSSM 1.3.3.004及之前版本中存在安全漏洞。远程攻击者可通过发送大量的IP数据包利用该漏洞造成拒绝服务（重启）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
