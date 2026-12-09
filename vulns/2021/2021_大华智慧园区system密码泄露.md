---
title: 大华智慧园区system密码泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2021-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QJp_ULWtHuwz_VdygGMffx-szGlXJiajGCRQGH2i-snl_UXcTC5RWjrn_MU5teTmivoCJGCZjIz-T5H2KD2w
references:
- https://www.ddpoc.com/DVB-2021-2871.html
---

# 大华智慧园区system密码泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QJp_ULWtHuwz_VdygGMffx-szGlXJiajGCRQGH2i-snl_UXcTC5RWjrn_MU5teTmivoCJGCZjIz-T5H2KD2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2021-09-28
- **PoC 状态**：Not yet public

## 描述

因为敏感目录并未进行鉴权，所以可以直接得到system的密码（采用MD5加密）

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2871.html
