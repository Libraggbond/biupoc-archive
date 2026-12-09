---
title: Esri Portal for ArcGIS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Esri Portal for ArcGIS
published: '2023-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yp9KZC6gxZpRf5U2ZVvKZ4T46mV0oAiH2n3J_4jxK7RvDJagsFkr8q8jdlZhfYjYG5PrJdDfvjHh0jdL88MjhBV3CgM
references:
- https://stack.chaitin.com/vuldb/detail/495e3fc8-97ce-4f39-9b63-24fbe2695400
---

# Esri Portal for ArcGIS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yp9KZC6gxZpRf5U2ZVvKZ4T46mV0oAiH2n3J_4jxK7RvDJagsFkr8q8jdlZhfYjYG5PrJdDfvjHh0jdL88MjhBV3CgM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Esri Portal for ArcGIS
- **收录日期**：2023-05-11
- **PoC 状态**：Not yet public

## 描述

Esri Portal For ArcGIS是美国环境系统研究所（Esri）公司的一种允许在组织内与其他人共享地图、场景、应用程序和其他地理信息的组件。 Esri Portal for ArcGIS 存在跨站脚本漏洞，该漏洞源于存在反射型XSS漏洞，可能允许未经身份验证的远程攻击者创建精心设计的链接执行任意 JavaScript 代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/495e3fc8-97ce-4f39-9b63-24fbe2695400
