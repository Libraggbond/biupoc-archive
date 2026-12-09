---
title: 三一谦成车辆监控综合管理系统 /platformSql SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 三一谦成车辆监控综合管理系统
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-5y1omcTiForjyR9n1kD-AazuRx-_ems_FjTHDfupmIW-5XFiR46Ix5QrSoV-Ja915xQZfll3aTVnZZF7nlgq_8ZWHqrdF4PhKwRgF2U_0QtXs24coUMt9MKujlwIqdqFoB7
references: []
---

# 三一谦成车辆监控综合管理系统 /platformSql SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-5y1omcTiForjyR9n1kD-AazuRx-_ems_FjTHDfupmIW-5XFiR46Ix5QrSoV-Ja915xQZfll3aTVnZZF7nlgq_8ZWHqrdF4PhKwRgF2U_0QtXs24coUMt9MKujlwIqdqFoB7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：三一谦成车辆监控综合管理系统
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

三一谦成科技有限公司的车辆监控综合管理系统，作为车联网领域的重要产品，以其全面、高效、智能的特点，广泛应用于各类车辆管理场景。是基于先进的物联网、大数据、云计算等技术，专为车辆监控与管理设计的一站式解决方案。该系统能够实现对车辆的实时监控、数据分析、异常报警、远程调度等功能，帮助用户提升车辆运营效率，降低运营成本，保障行车安全。由于三一谦成车辆监控综合管理系统 /gps-web/platformSql 接口未做任何访问控制和输入校验或过滤，导致未经身份验证的远程攻击者可利用此接口执行任意SQL语句，获取管理员账号密码造成信息泄露，深入利用还可能获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
