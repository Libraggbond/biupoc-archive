---
title: 泛微OA系统 SyncUserInfo.jsp接口信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DGUD7nKg4ZwNL-fHpRNmB83I8oi0VO5Cm-To9yfpWHClu5MkQK6q7MJyMoiQ7r5E5pH1iuqaMRkPnkDhUUUyfJ3QMw_M070nts9QHk2r42XXzw
references:
- https://www.ddpoc.com/DVB-2021-2078.html
---

# 泛微OA系统 SyncUserInfo.jsp接口信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DGUD7nKg4ZwNL-fHpRNmB83I8oi0VO5Cm-To9yfpWHClu5MkQK6q7MJyMoiQ7r5E5pH1iuqaMRkPnkDhUUUyfJ3QMw_M070nts9QHk2r42XXzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微OA系统 SyncUserInfo.jsp接口认证不严，导致可以绕过认证访问信息页面，并通过获得的 loginpass 信息，通过默认密码登录该系统

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2078.html
