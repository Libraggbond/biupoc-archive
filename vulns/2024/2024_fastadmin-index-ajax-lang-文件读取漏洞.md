---
title: FastAdmin /index/ajax/lang 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: fastadmin
product: FastAdmin
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iS6kdrMOx2XieSw7xXh9GtHthLkhh2PKN_YpdBpkPq-_MlmKEpeNeIHSgEeigkM00EeMBr53j9t7fB-64ZcyhLNldlx3zhJj
references:
- https://gobysec.net/updates#FastAdmin
---

# FastAdmin /index/ajax/lang 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iS6kdrMOx2XieSw7xXh9GtHthLkhh2PKN_YpdBpkPq-_MlmKEpeNeIHSgEeigkM00EeMBr53j9t7fB-64ZcyhLNldlx3zhJj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：FastAdmin
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

FastAdmin是一款基于ThinkPHP+Bootstrap开发的快速后台开发框架，FastAdmin基于Apache2.0开源协议发布，免费且不限制商业使用，目前被广泛应用于各大行业应用后台管理。FastAdmin&nbsp;/index/ajax/lang 路径下存在文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#FastAdmin
