---
title: Collectric CMU电子设备控制器-硬编码登录信息
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: Collectric CMU
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sDpMM5p7wYn0KnsSblUM4wOCnzaxUhWg_EP3te3q2esImzUX4t-gQPVAcMjDuWbu9_hIOhWEUC-2sc-jaWUQPnp0CwVS7w-uP6hInu2tdVz9ky7-
references:
- https://www.ddpoc.com/DVB-2021-152.html
---

# Collectric CMU电子设备控制器-硬编码登录信息

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sDpMM5p7wYn0KnsSblUM4wOCnzaxUhWg_EP3te3q2esImzUX4t-gQPVAcMjDuWbu9_hIOhWEUC-2sc-jaWUQPnp0CwVS7w-uP6hInu2tdVz9ky7-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Collectric CMU
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Collectric CMU电子设备控制器 【漏洞描述】 CollectricCMU是瑞典制造的用于诸如汽车加热器、露营地等电子设备的控制器设备，由运行Linux2.6.30的具有PHP管理接口的NGW板供电。该设备存在硬编码的登录信息。攻击者可利用硬编码登录所有设备，修改设备配置，远程控制整个设备，影响用户使用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-152.html
