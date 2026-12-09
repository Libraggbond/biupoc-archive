---
title: MeterSphere PluginController 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码注入
vendor: metersphere
product: MeterSphere
published: '2022-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_7cDy0j69hRP8sA1RSyYnRYGeA8xe-NMTY1qVZBcLohmImf4OXd_RyqhcJJ4BsUii3zOAJ52QedOqdHcRL7P8xt6UD7Fkwu8GgxiOwv5tYo
references:
- https://www.ddpoc.com/DVB-2022-3244.html
---

# MeterSphere PluginController 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_7cDy0j69hRP8sA1RSyYnRYGeA8xe-NMTY1qVZBcLohmImf4OXd_RyqhcJJ4BsUii3zOAJ52QedOqdHcRL7P8xt6UD7Fkwu8GgxiOwv5tYo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码注入
- **影响产品**：MeterSphere
- **收录日期**：2022-01-13
- **PoC 状态**：Not yet public

## 描述

MeterSphere 是一站式开源持续测试平台，涵盖测试跟踪、接口测试、性能测试、团队协作等功能。该漏洞是因为plugin接口未做鉴权，导致未授权用户可以通过该接口上传恶意文件，进而触发远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3244.html
