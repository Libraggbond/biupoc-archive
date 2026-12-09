---
title: 通达OA /wiki/cp/ct/delete.php 路径存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2023-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qtt_4YVipllyhSTHKprOwcdlDkgEaxhwlEi4gXKQvv2WB-olf9aiOsP80blOyQqPDEhZ3SFUfEmGJA85QcBcFrvVL__6nGJo9DxKr85Z0Bb5MkJVtDQ
references: []
---

# 通达OA /wiki/cp/ct/delete.php 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qtt_4YVipllyhSTHKprOwcdlDkgEaxhwlEi4gXKQvv2WB-olf9aiOsP80blOyQqPDEhZ3SFUfEmGJA85QcBcFrvVL__6nGJo9DxKr85Z0Bb5MkJVtDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2023-11-25
- **PoC 状态**：Not yet public

## 描述

TONGDA Office Anywhere是一套协同办公OA系统。 TONGDA Office Anywhere 2017 11.9及之前版本存在SQL注入漏洞，该漏洞源于文件general/wiki/cp/ct/delete.php的参数PROJ_ID_STR会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
