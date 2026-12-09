---
title: 锐捷以及天融信上网行为管理系统 static_convert.php 远程命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: 天融信
product: 锐捷新天融信上网行为管理系统
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/frbGX6rHeg0ZTOC0iR_61A4P_V7buJCRqjQZEUi57aYq2Z6bsdkA_M--SU2s6v9SpQVGBtCIFYv0p5hJ76cZGLOhg0I2vSFOm6ETTG07jVnPgLxrxXWUj5vhebNt-2XSPnhk12EIbBZl2jg4SkHVsSxwY7g
references: []
---

# 锐捷以及天融信上网行为管理系统 static_convert.php 远程命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/frbGX6rHeg0ZTOC0iR_61A4P_V7buJCRqjQZEUi57aYq2Z6bsdkA_M--SU2s6v9SpQVGBtCIFYv0p5hJ76cZGLOhg0I2vSFOm6ETTG07jVnPgLxrxXWUj5vhebNt-2XSPnhk12EIbBZl2jg4SkHVsSxwY7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：锐捷新天融信上网行为管理系统
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

锐捷、天融信上网行为管理系统存在远程代码执行漏洞。此漏洞是由于static_convert.php对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
