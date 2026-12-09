---
title: 多企源 基础数据支撑系统 checkLogin.action 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 多企源基础数据支撑系统
published: '2024-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tJrGucfV4uNKDQJ133SuAGqEP6O_-jFvE1hs6aqlq4P0w40_S96Ho49_LFkVFuepCSannvYAVMQY9aKzgDGkU6_t2VQyWBLISUWy2XgMIpf_EcJFf8_IK8rVvYhScv7eBwTRKaw
references: []
---

# 多企源 基础数据支撑系统 checkLogin.action 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tJrGucfV4uNKDQJ133SuAGqEP6O_-jFvE1hs6aqlq4P0w40_S96Ho49_LFkVFuepCSannvYAVMQY9aKzgDGkU6_t2VQyWBLISUWy2XgMIpf_EcJFf8_IK8rVvYhScv7eBwTRKaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：多企源基础数据支撑系统
- **收录日期**：2024-08-30
- **PoC 状态**：Not yet public

## 描述

多企源-基础数据支撑系统是重庆多企源科技有限公司旗下一款对数据集中管理处理平台。多企源-基础数据支撑系统由于对用户输入校验不严格，导致存在sql注入漏洞，从而使得系统处于不安全的状态。此外由于该系统大部分使用的数据库为MSSQL，可能将导致命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
