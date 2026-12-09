---
title: 泛微e-cology QRcodeBuildAction 存在认证绕过导致 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,认证绕过/未认证
vendor: 泛微
product: 泛微e-cology
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n1xKAR4UZvfmHTMEh8gBaassU2bVT2O7NqBjgoltxYO0QGyyvtqFK_YXqa2xa_Em_CzJhc_2ouMUFY7CETWEaelpjqkVRag4IE3Z6UE2aFZCYhTdu_TyljIuxipWvrbDsDv0AI4
references:
- https://www.ddpoc.com/DVB-2024-7578.html
---

# 泛微e-cology QRcodeBuildAction 存在认证绕过导致 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n1xKAR4UZvfmHTMEh8gBaassU2bVT2O7NqBjgoltxYO0QGyyvtqFK_YXqa2xa_Em_CzJhc_2ouMUFY7CETWEaelpjqkVRag4IE3Z6UE2aFZCYhTdu_TyljIuxipWvrbDsDv0AI4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,认证绕过/未认证
- **影响产品**：泛微e-cology
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是一款由泛微网络科技开发的协同管理平台，支持人力资源、财务、行政等多功能管理和移动办公。泛微e-cology 9.0QRcodeBuildAction 存在认证绕过导致 SQL 注入漏洞，攻击者可利用此漏洞获取数据库中敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7578.html
