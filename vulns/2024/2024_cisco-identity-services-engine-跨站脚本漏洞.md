---
title: Cisco Identity Services Engine 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Gin
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pDUZgHpsPuBc0jnW0IaqTLH5y7sSMNIHr-3fmFlLXQtN7_cZATnlaTUVs3T5gKb3K1kUm_wUpIYOGf4x1Pb57Vm54hbUfrzG-v-Hyw
references: []
---

# Cisco Identity Services Engine 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pDUZgHpsPuBc0jnW0IaqTLH5y7sSMNIHr-3fmFlLXQtN7_cZATnlaTUVs3T5gKb3K1kUm_wUpIYOGf4x1Pb57Vm54hbUfrzG-v-Hyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gin
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Identity Services Engine（Cisco ISE）是美国思科（Cisco）公司的一款环境感知平台（ISE身份服务引擎）。该平台通过收集网络、用户和设备中的实时信息，制定并实施相应策略来监管网络。 Cisco Identity Services Engine存在跨站脚本漏洞，该漏洞源于受影响系统的基于Web的管理界面对用户提供的输入验证不足。经过身份验证的远程攻击者绕过授权机制或进行跨站脚本(XSS)攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
