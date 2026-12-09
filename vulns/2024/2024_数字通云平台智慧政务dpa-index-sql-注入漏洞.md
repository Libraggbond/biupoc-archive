---
title: 数字通云平台智慧政务DPA /index SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 数字通云平台智慧政务DPA
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c5i1_uttHNzaYMTI3SdBNZcG85vwuqaC4YNFjUQM7b_LSst_dECLSDMej-g568v2RroUOeVbQYUSvZr6zKQfxkvi211uMSU438qbuEa0p6lIE3kk
references: []
---

# 数字通云平台智慧政务DPA /index SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c5i1_uttHNzaYMTI3SdBNZcG85vwuqaC4YNFjUQM7b_LSst_dECLSDMej-g568v2RroUOeVbQYUSvZr6zKQfxkvi211uMSU438qbuEa0p6lIE3kk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：数字通云平台智慧政务DPA
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

北京数字通软件有限公司(简称数字通)是业界领先的数字化办公软件提供商,依托协同办公系列管理软件为基础平台，帮助企业优化资产配置，提升运营效率。数字通云平台智慧政务DPA程序中对于用户提交的参数未做过滤直接拼接到SQL语句中执行，导致参数中的特殊字符破坏了SQL语句原有逻辑，攻击者可以利用该漏洞执行任意SQL语句，如查询数据、下载数据、写入webshell、执行系统命令以及绕过登录限制等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
