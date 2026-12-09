---
title: 360-天擎系统 save_client_log.json sql注入
cve: ''
severity: 高危
type: sql注入
vendor: ''
product: 360天擎系统
published: '2021-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M5HljB1lH4Z5ha051K9OoshXOj8u6n-5dqXCGMdxDJBT94b1Y3lB_2xb5s93wTnGUdH5W2i4SEcqQ5qPtKYBMpacyytyjE3dJqc
references:
- https://www.ddpoc.com/DVB-2021-2864.html
---

# 360-天擎系统 save_client_log.json sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M5HljB1lH4Z5ha051K9OoshXOj8u6n-5dqXCGMdxDJBT94b1Y3lB_2xb5s93wTnGUdH5W2i4SEcqQ5qPtKYBMpacyytyjE3dJqc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：sql注入
- **影响产品**：360天擎系统
- **收录日期**：2021-09-27
- **PoC 状态**：Not yet public

## 描述

天擎是奇安信的一款终端安全管理系统产品，该产品集防病毒、终端安全管控、终端准入、终端审计、外设管控、EDR等功能于一体，权限极高。文件save_client_log.json处存在sql内容拼接，造成sql注入，攻击者可以利用此漏洞写入webshell,获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2864.html
