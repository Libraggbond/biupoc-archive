---
title: 通达OA /notify/manage/delete.php 路径存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2023-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/99vqG53-K0FOMRbW17OIUnD63cc5x29uHLrZ-AmBtYFC4n1FstPkbRHFjxHagKVxG5BC1eBsEUnA6dDGD2buFf654QQOK9nlLpzFcCTprusCBH79fAJEyKo
references:
- https://stack.chaitin.com/vuldb/detail/25a288cf-a614-4d5b-9b4f-19f90a770525
---

# 通达OA /notify/manage/delete.php 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/99vqG53-K0FOMRbW17OIUnD63cc5x29uHLrZ-AmBtYFC4n1FstPkbRHFjxHagKVxG5BC1eBsEUnA6dDGD2buFf654QQOK9nlLpzFcCTprusCBH79fAJEyKo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2023-12-09
- **PoC 状态**：Not yet public

## 描述

TONGDA Office Anywhere是一套协同办公OA系统。 TONGDA Office Anywhere 2017 11.10之前版本存在SQL注入漏洞，该漏洞源于general/notify/manage/delete.php 存在未知函数，通过参数DELETE_STR导致 SQL 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/25a288cf-a614-4d5b-9b4f-19f90a770525
