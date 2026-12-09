---
title: 360新天擎系统 upload_client_conf.json sql注入
cve: ''
severity: 高危
type: sql注入
vendor: ''
product: 360新天擎系统
published: '2021-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W4FNNWdz1Hm3Urt1_eaaLOrFG7xwmxFfY08vb78nR5V-BJwV1ES_OzGaK2H3to-wbnGoP6925KtaqmoHU5F9Vu-MSXhnrlz15bz4Bn7a4A
references:
- https://www.ddpoc.com/DVB-2021-2863.html
---

# 360新天擎系统 upload_client_conf.json sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W4FNNWdz1Hm3Urt1_eaaLOrFG7xwmxFfY08vb78nR5V-BJwV1ES_OzGaK2H3to-wbnGoP6925KtaqmoHU5F9Vu-MSXhnrlz15bz4Bn7a4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：sql注入
- **影响产品**：360新天擎系统
- **收录日期**：2021-09-27
- **PoC 状态**：Not yet public

## 描述

天擎是奇安信的一款终端安全管理系统产品，该产品集防病毒、终端安全管控、终端准入、终端审计、外设管控、EDR等功能于一体，权限极高。文件upload_client_conf.json处存在sql内容拼接，造成sql注入，攻击者可以利用此漏洞写入webshell,获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2863.html
