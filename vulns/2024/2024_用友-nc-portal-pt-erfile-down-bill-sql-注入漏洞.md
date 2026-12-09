---
title: 用友 NC /portal/pt/erfile/down/bill SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3JEAR5kyAKMKUfzKksF6ysFlaiivp0p3yNAv93nTEyCahRWhYuNZn-aQDhRRl9_i9BE2i9udJRvnIVbMRh8y47AnNKw-b29LFdGw3UqwNg
references:
- https://gobysec.net/updates#Yongyou
---

# 用友 NC /portal/pt/erfile/down/bill SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3JEAR5kyAKMKUfzKksF6ysFlaiivp0p3yNAv93nTEyCahRWhYuNZn-aQDhRRl9_i9BE2i9udJRvnIVbMRh8y47AnNKw-b29LFdGw3UqwNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

用友NC系统是一款全面的企业管理软件，涵盖财务、人力资源、供应链等多个领域，助力企业实现信息化管理和业务优化。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yongyou
