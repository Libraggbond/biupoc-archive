---
title: OpenLDAP 'ud'群组可写漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: LDAP
published: '2000-10-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1EG2PfluXIlgOUow_nZzATnB3hinmUeoywpiER6-glnCWrAuwQFSzZlR-R6O9icVrPTvZMVNEkI
references:
- https://stack.chaitin.com/vuldb/detail/be2980c3-430a-4a05-9f20-f6202ac10999
---

# OpenLDAP 'ud'群组可写漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1EG2PfluXIlgOUow_nZzATnB3hinmUeoywpiER6-glnCWrAuwQFSzZlR-R6O9icVrPTvZMVNEkI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：LDAP
- **收录日期**：2000-10-20
- **PoC 状态**：Not yet public

## 描述

OpenLDAP 1.2.11及其之前的版本不正确安装权限为群组可写的ud二进制代码，该群组的任意用户可以利用该漏洞借助特洛伊木马移动二进制代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/be2980c3-430a-4a05-9f20-f6202ac10999
