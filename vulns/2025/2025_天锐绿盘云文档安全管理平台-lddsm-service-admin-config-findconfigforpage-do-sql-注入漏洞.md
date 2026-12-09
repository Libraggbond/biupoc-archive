---
title: 天锐绿盘云文档安全管理平台 /lddsm/service/../admin/config/findConfigForPage.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盘云文档安全管理平台
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FQaml1tjruyDUBhz9C1jSqLcG_fPrH0FzBjQ0vrGuocfhZV5Cu9Yo5HH260XLSkqI_PudTmf5QCW8FHDNkcauDWfqrH4QpKec3HsBUQVFgavz23UyYck4rlfevZ1kfocPq0eXIlUvSoaoqbF_HdIE_rc_Zn7WReP6Bnsr9ssbzOjxd_TRZxR
references:
- https://github.com/leyiang12138/-POC-/tree/main/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0findForPage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5
---

# 天锐绿盘云文档安全管理平台 /lddsm/service/../admin/config/findConfigForPage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FQaml1tjruyDUBhz9C1jSqLcG_fPrH0FzBjQ0vrGuocfhZV5Cu9Yo5HH260XLSkqI_PudTmf5QCW8FHDNkcauDWfqrH4QpKec3HsBUQVFgavz23UyYck4rlfevZ1kfocPq0eXIlUvSoaoqbF_HdIE_rc_Zn7WReP6Bnsr9ssbzOjxd_TRZxR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盘云文档安全管理平台
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档安全管理平台存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，利用该漏洞获取数据库中的敏感信息或执行任意SQL命令，从而对系统造成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/leyiang12138/-POC-/tree/main/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0findForPage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5
