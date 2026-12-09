---
title: Array Networks AG/vxAG 命令注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Array Networks AG vxAG
published: '2022-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k7Aimyp_NpmjnG3ZXVBCSMQGsiqjBlbRbnqwIMO_7B3g9kyDdMNM_HF4Hd7lwsCWTFJ0SiWVtzG7z1ek2P5v3nEACVA
references:
- https://stack.chaitin.com/vuldb/detail/3046ece1-a7e7-467d-8189-f0034ded073b
---

# Array Networks AG/vxAG 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k7Aimyp_NpmjnG3ZXVBCSMQGsiqjBlbRbnqwIMO_7B3g9kyDdMNM_HF4Hd7lwsCWTFJ0SiWVtzG7z1ek2P5v3nEACVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Array Networks AG vxAG
- **收录日期**：2022-10-13
- **PoC 状态**：Not yet public

## 描述

Array Networks AG/vxAG是美国安瑞科技（Array Networks）公司的一款 Array SSL-VPN 网关产品。 Array Networks AG/vxAG with ArrayOS AG 9.4.0.469之前的版本存在安全漏洞，该漏洞源于其允许未经身份验证的攻击者实现命令注入，导致权限升级和对系统的控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3046ece1-a7e7-467d-8189-f0034ded073b
