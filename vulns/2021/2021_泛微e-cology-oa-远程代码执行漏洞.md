---
title: 泛微e-cology OA 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 泛微
product: 泛微ecologyOA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BxIgZwz7A_GelcSO1duFHKRe-4PeEMITHqxJmqaNsh9hgQXazSRvaTk0OsFTHMPNFUn0c8bXNh7m8u66PIl1Al-s6BUa
references:
- https://www.ddpoc.com/DVB-2021-1988.html
---

# 泛微e-cology OA 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BxIgZwz7A_GelcSO1duFHKRe-4PeEMITHqxJmqaNsh9hgQXazSRvaTk0OsFTHMPNFUn0c8bXNh7m8u66PIl1Al-s6BUa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：泛微ecologyOA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微协同管理应用平台（e-cology）是一套兼具企业信息门户、知识管理、数据中心、工作流管理、人力资源管理、客户与合作伙伴管理、项目管理、财务管理、资产管理功能的协同商务平台。</br>泛微e-cologyOA系统存在远程代码执行漏洞。该漏洞存在于泛微协同管理应用平台OA系统的BeanShell组件中，该组件为系统自带且允许未授权访问。攻击者通过调用BeanShell组件的问题接口可直接在目标服务器上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1988.html
