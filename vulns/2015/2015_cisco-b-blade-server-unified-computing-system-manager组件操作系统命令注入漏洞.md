---
title: Cisco B Blade Server Unified Computing System Manager组件操作系统命令注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: cisco
product: Cisco UCS Manager
published: '2015-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/duwQsh8JPRQuZ5iv6G-CPCI9POOvi9b48pf6bxdPPWcx17MFBudupOEtymyyMQeSNKU0RSZMRmp9KvPAxtcjFWIs5MoFhkrWd2OxLA26AjKECrwnxeTl1m6kL7o5EAmXtAq3m6RkIOPs-yv1cuOX1jyVYY4
references: []
---

# Cisco B Blade Server Unified Computing System Manager组件操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/duwQsh8JPRQuZ5iv6G-CPCI9POOvi9b48pf6bxdPPWcx17MFBudupOEtymyyMQeSNKU0RSZMRmp9KvPAxtcjFWIs5MoFhkrWd2OxLA26AjKECrwnxeTl1m6kL7o5EAmXtAq3m6RkIOPs-yv1cuOX1jyVYY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco UCS Manager
- **收录日期**：2015-07-21
- **PoC 状态**：Not yet public

## 描述

Cisco Unified Computing System（UCS）on B Blade Server devices是美国思科（Cisco）公司的一套运行于B系列刀片式服务器中的统一计算系统。Manager是其中的一个管理组件。 Cisco B Blade Server设备上的Cisco UCS 2.2(3b)版本的Manager组件中存在安全漏洞，该漏洞源于程序没有充分过滤输入。经身份验证的本地攻击者可通过在subordinate fabric interconnect中提交特制的CLI命令利用该漏洞获取权限，注入并执行任意CLI命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
