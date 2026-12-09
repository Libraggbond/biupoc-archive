---
title: 悦库企业网盘 /user/login/.html SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 悦库企业网盘
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/an4BiPnmQZd8oTIaayiyFGLASx_R4wSF2pwLOfO37N0i4WcKm_Tr1SlVK8Wfst5V6UY8Xt09V3FjBXK0SOxuF5RLzDJcvQ9RIuwFFvIdZmI
references:
- https://gobysec.net/updates#Yueku
---

# 悦库企业网盘 /user/login/.html SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/an4BiPnmQZd8oTIaayiyFGLASx_R4wSF2pwLOfO37N0i4WcKm_Tr1SlVK8Wfst5V6UY8Xt09V3FjBXK0SOxuF5RLzDJcvQ9RIuwFFvIdZmI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：悦库企业网盘
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

悦库企业网盘是一款专为满足企业文件管理、协同办公、文件共享需求而设计的私有部署安全、简单的企业文件管理系统。悦库企业网盘 /user/login/.html路径下POST请求参数account存在SQL注入漏洞，攻击者可以通过构造payload获取数据库敏感信息，甚至获取权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yueku
