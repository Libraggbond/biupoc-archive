---
title: IceHrm 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: ''
product: IceHrm
published: '2022-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vhpi2kQLsQ7KGw_IbsghcOKfelVh2ndHgCo2uMspf-6Cl9bpS8MFUXnVxSH0rFqdWYkP9VC1wE3g6A
references: []
---

# IceHrm 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vhpi2kQLsQ7KGw_IbsghcOKfelVh2ndHgCo2uMspf-6Cl9bpS8MFUXnVxSH0rFqdWYkP9VC1wE3g6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：IceHrm
- **收录日期**：2022-04-13
- **PoC 状态**：Not yet public

## 描述

IceHrm是一套人力资源管理（Hrm）系统。该系统包括员工管理、休假管理和薪酬管理等功能。 IceHrm 31.0.0.0S版本存在安全漏洞，该漏洞源于软件中缺少对于跨站请求伪造的token验证，导致跨站请求伪造漏洞。攻击者利用该漏洞可导致演示账户删除

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
