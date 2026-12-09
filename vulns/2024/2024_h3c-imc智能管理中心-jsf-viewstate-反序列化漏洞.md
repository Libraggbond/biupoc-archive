---
title: H3C iMC智能管理中心 JSF ViewState 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: H3C iMC
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ejMvKM9V07QRXLpSPXr1Yi6muZXcz_L_ZOV0eHBB8pCpQSKihb9bhDEC0MqY5pGPse3Hx5_iRJzmjVEh0rXAB-yKKApygoGVko0utwejgMoXqkMcEA
references: []
---

# H3C iMC智能管理中心 JSF ViewState 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ejMvKM9V07QRXLpSPXr1Yi6muZXcz_L_ZOV0eHBB8pCpQSKihb9bhDEC0MqY5pGPse3Hx5_iRJzmjVEh0rXAB-yKKApygoGVko0utwejgMoXqkMcEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：H3C iMC
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

H3C iMC 智能管理中心存在反序列化漏洞。攻击者可以通过构造特定的请求，利用反序列化漏洞远程执行代码。攻击者可以发送特制的 POST 请求，通过 /byod/index.xhtml 或其他相关路径传递恶意 payload，从而在受影响的系统上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
