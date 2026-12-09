---
title: 南北软件ERP /snsoft/tool/ListDir.jsp 目录遍历漏洞
cve: ''
severity: 中危
type: 目录遍历,AI,HW-2025
vendor: ''
product: 南北软件
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dbLDrzFzIWipt1kpX8TU9CTJY-E-pqAHKqPnzGs2CkULk12Aad4WbcgfB4xnjhxC7hv-iFz65yguE1YC4MoX-umxgMBkwHXtaqgh6KpQCNOaS_lHgBY
references:
- https://nosec.org/m/share/5890.html
- https://nosec.org/home/detail/5890.html
---

# 南北软件ERP /snsoft/tool/ListDir.jsp 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dbLDrzFzIWipt1kpX8TU9CTJY-E-pqAHKqPnzGs2CkULk12Aad4WbcgfB4xnjhxC7hv-iFz65yguE1YC4MoX-umxgMBkwHXtaqgh6KpQCNOaS_lHgBY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历,AI,HW-2025
- **影响产品**：南北软件
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

南北软件ERP是一款企业资源计划管理系统。该漏洞存在于/snsoft/tool/ListDir.jsp路径中，攻击者可通过构造恶意请求（如DIR=../../）遍历服务器目录，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5890.html
- https://nosec.org/home/detail/5890.html
