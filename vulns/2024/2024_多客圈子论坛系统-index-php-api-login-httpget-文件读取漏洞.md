---
title: 多客圈子论坛系统 /index.php/api/login/httPGet 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 多客圈子论坛系统
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ae-y-crtLiesp2wz5j3wHb3xNAWQq7gbDbf-gNVlHq5If-ZAVNKFwxkoPPz65WiQtKVqcJg6n9qQTBGI6tXeoJwOO-BMBocemU8nt-EwlrIozY4ExFjZR9jeOqlY_UrdWNLhWm0
references:
- https://gobysec.net/updates#Duoke
---

# 多客圈子论坛系统 /index.php/api/login/httPGet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ae-y-crtLiesp2wz5j3wHb3xNAWQq7gbDbf-gNVlHq5If-ZAVNKFwxkoPPz65WiQtKVqcJg6n9qQTBGI6tXeoJwOO-BMBocemU8nt-EwlrIozY4ExFjZR9jeOqlY_UrdWNLhWm0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：多客圈子论坛系统
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

多客圈子论坛系统一款全开源支持免费商用的圈子社区论坛系统。多客圈子论坛系统的httpGet接口存在任意文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（系统配置文件）等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Duoke
