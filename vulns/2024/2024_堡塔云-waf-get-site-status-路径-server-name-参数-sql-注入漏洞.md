---
title: 堡塔云 WAF get_site_status 路径 server_name 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 堡塔云WAF
published: '2024-04-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CBoU1UlwZMvMaAOYqDsYSA1MGdWKDUuSX-InBvdr5AeyjYCr7kY-nVh8lp5aQRuDyu_JV3nVHcXGlRCgRitM7ELbD_Hbrg4fVPqrM5kCS1S8UN5Z3c-dHRBBtaIquehUSXIx
references:
- https://www.ddpoc.com/DVB-2024-6605.html
---

# 堡塔云 WAF get_site_status 路径 server_name 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CBoU1UlwZMvMaAOYqDsYSA1MGdWKDUuSX-InBvdr5AeyjYCr7kY-nVh8lp5aQRuDyu_JV3nVHcXGlRCgRitM7ELbD_Hbrg4fVPqrM5kCS1S8UN5Z3c-dHRBBtaIquehUSXIx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：堡塔云WAF
- **收录日期**：2024-04-02
- **PoC 状态**：Not yet public

## 描述

堡塔云WAF是免费的WAF防火墙，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息还可以在高权限的情况下向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6605.html
