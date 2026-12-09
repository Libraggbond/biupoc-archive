---
title: Sonatype Nexus Repository Manager 存储型XSS漏洞
cve: ''
severity: ''
type: XSS
vendor: sonatype
product: Sonatype Nexus Repository
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BSpVaqGy118yxGK_nJml-5xkvcn3ATuQeiMP3ODMrMH8wolhlNBYutIscX6gqKarjRGA_S9pJqwY0N8vxtFRpWF4vW65900bDjENrm0
references: []
---

# Sonatype Nexus Repository Manager 存储型XSS漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BSpVaqGy118yxGK_nJml-5xkvcn3ATuQeiMP3ODMrMH8wolhlNBYutIscX6gqKarjRGA_S9pJqwY0N8vxtFRpWF4vW65900bDjENrm0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：XSS
- **影响产品**：Sonatype Nexus Repository
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

Sonatype Nexus Repository Manager中报告了一个存储的跨站点脚本漏洞。该漏洞是由于Java类ContentSelectorsApiResource中的输入验证不足所致。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
