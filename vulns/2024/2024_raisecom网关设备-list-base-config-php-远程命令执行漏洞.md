---
title: RAISECOM网关设备 list_base_config.php 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: RAISECOM网关设备
published: '2024-07-30 15:55:10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zhCwRPJJ0tzZRowfKbh9OEoZxBlEuecDjh76-wQkhw_5jO2mYLx8MHxAjuGy6Vk6q1Jk5CeFLWAYjcC4Vv880NaMeGVbY3kQe9xZha_oz90OlJa-djEvLuI_2Dg-
references:
- https://stack.chaitin.com/vuldb/detail/6f7c7d4f-2d67-4d37-8232-536565a15f12
---

# RAISECOM网关设备 list_base_config.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zhCwRPJJ0tzZRowfKbh9OEoZxBlEuecDjh76-wQkhw_5jO2mYLx8MHxAjuGy6Vk6q1Jk5CeFLWAYjcC4Vv880NaMeGVbY3kQe9xZha_oz90OlJa-djEvLuI_2Dg-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：RAISECOM网关设备
- **收录日期**：2024-07-30 15:55:10
- **PoC 状态**：Not yet public

## 描述

RAISECOM网关设备的list_base_config.php接口存在远程命令执行漏洞。攻击者可以通过发送特制的GET请求，利用该接口在服务器上执行恶意命令，从而创建并执行恶意PHP文件。由于缺乏对输入参数的有效验证，攻击者能够通过构造恶意请求在服务器上执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6f7c7d4f-2d67-4d37-8232-536565a15f12
