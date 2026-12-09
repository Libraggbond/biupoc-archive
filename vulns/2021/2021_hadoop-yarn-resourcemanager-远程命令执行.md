---
title: Hadoop YARN ResourceManager-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Hadoop YARN ResourceManager
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t0Lig-G76uWgH3AkeFfbLSH4YjUUdDGcwlxhAyblspQPasy0tWOabYYbO6K2wVjTv5G_zFeleLiojIhtrz2o-nn2QuWh_GluMA
references:
- https://www.ddpoc.com/DVB-2021-273.html
---

# Hadoop YARN ResourceManager-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t0Lig-G76uWgH3AkeFfbLSH4YjUUdDGcwlxhAyblspQPasy0tWOabYYbO6K2wVjTv5G_zFeleLiojIhtrz2o-nn2QuWh_GluMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Hadoop YARN ResourceManager
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Hadoop YARN 【涉及版本】Hadoop YARN 【漏洞描述】 Hadoop YARN （Yet Another ResourceNegotiator，另一种资源协调者）是一种新的 Hadoop资源管理器，它是一个通用资源管理系统，可为上层应用提供统一的资源管理和调度，它的引入为集群在利用率、资源统一管理和数据共享等方面带来了巨大好处。 HadoopYARN ResourceManager存在安全漏洞，黑客在未授权的情况下可执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-273.html
