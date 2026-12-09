---
title: Nacos jwt 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: nacos
product: Nacos jwt
published: '2023-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A1PynYfoPDtjr_PgO38tqYfrff-HN3cOZ5-K0Kjm7jy9oClIWTpl9oMwMtPqBBAKa8Cm4l_4xA
references:
- https://gobysec.net/updates#Nacos
---

# Nacos jwt 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A1PynYfoPDtjr_PgO38tqYfrff-HN3cOZ5-K0Kjm7jy9oClIWTpl9oMwMtPqBBAKa8Cm4l_4xA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **影响产品**：Nacos jwt
- **收录日期**：2023-10-19
- **PoC 状态**：Not yet public

## 描述

Nacos 提供了一组简单易用的特性集，帮助您快速实现动态服务发现、服务配置、服务元数据及流量管理。Nacos 使用了默认的 secret.key，则攻击者可利用默认 secret.key 生成 JWT Token，从而造成权限绕过访问到相关 API 接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Nacos
