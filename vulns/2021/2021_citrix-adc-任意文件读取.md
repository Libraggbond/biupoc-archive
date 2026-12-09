---
title: Citrix ADC 任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: citrix
product: Citrix ADC
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hkeyY4IALDznvww6Czx2MkLH4fcDrV8nZY3oxIeq2qOOAh8JN5fTCB2d1JJCC5bibu3q4YvO
references:
- https://www.ddpoc.com/DVB-2021-2175.html
---

# Citrix ADC 任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hkeyY4IALDznvww6Czx2MkLH4fcDrV8nZY3oxIeq2qOOAh8JN5fTCB2d1JJCC5bibu3q4YvO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Citrix ADC
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】 Citrix ADC 【涉及版本】Citrix ADC和Citrix Gateway 13.0版本，Citrix ADC和NetScalerGateway 12.1版本，Citrix ADC和NetScaler Gateway 12.0版本，Citrix ADC和NetScaler Gateway11.1版本 【漏洞描述】攻击者利用默认用户名nsroot,通过精心构造的请求包获取session，进而进行文件读取，获得敏感信息控制主机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2175.html
