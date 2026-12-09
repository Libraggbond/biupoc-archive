---
title: 通达OA /wiki/cp/manage/delete.php 路径存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: tongda2000
product: tongda OA
published: '2023-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KSPpP48hJ8M2uYEKAjgA5unpimqE5bzDWYZULipJ5ugnA-9peHlUWsC9hdb8CSD6s3WODdkf-QymI7x4d6sFwNBgnC4d2wqVRU7IbFeG5oXmc38mBBFwxybf
references: []
---

# 通达OA /wiki/cp/manage/delete.php 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KSPpP48hJ8M2uYEKAjgA5unpimqE5bzDWYZULipJ5ugnA-9peHlUWsC9hdb8CSD6s3WODdkf-QymI7x4d6sFwNBgnC4d2wqVRU7IbFeG5oXmc38mBBFwxybf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：tongda OA
- **收录日期**：2023-12-09
- **PoC 状态**：Not yet public

## 描述

Tongda2000是中国通达（Tongda）公司的一套网络智能办公系统。 Tongda OA 2017 11.10及之前版本存在SQL注入漏洞，该漏洞源于general/wiki/cp/manage/delete.php 存在未知函数，通过参数 TERM_ID_STR 导致 SQL 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
