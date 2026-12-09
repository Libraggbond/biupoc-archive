---
title: 用友U8-OA /test.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: 两高一弱,SQL注入
vendor: 用友
product: 用友U8-OA
published: '2024-09-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7lzPnMtX4DRZZhE5_coTUU7gQAgY57NSAltw2rDMIxT7KvLE70uBnyK29kXKSrTwZSJNqcHsL7HsEsH5KxPJ
references: []
---

# 用友U8-OA /test.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7lzPnMtX4DRZZhE5_coTUU7gQAgY57NSAltw2rDMIxT7KvLE70uBnyK29kXKSrTwZSJNqcHsL7HsEsH5KxPJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：两高一弱,SQL注入
- **影响产品**：用友U8-OA
- **收录日期**：2024-09-20
- **PoC 状态**：Not yet public

## 描述

用友U8-OA(U8协同办公软件)，面向广大的企事业组织管理而设计，是基于互联网的高效协同工作平台。用友 U8 OA test.jsp文件存在 SQL注入漏洞，其s1参数未做过滤导致sql注入，攻击者未经授权可以访问数据库中的数据，对系统造成破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
