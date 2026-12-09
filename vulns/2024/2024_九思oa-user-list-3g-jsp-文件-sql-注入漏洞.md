---
title: 九思OA user_list_3g.jsp 文件 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 九思
product: 九思OA
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cz9-KB6oKNyVwlxKEOB0GlLpRf-oQf_em84me9f-70YhrDWiv-r2e8tlSaCcZD7vEvsjHoTDAHgveXiyPKhVLnx7WmCSPEVWEoo7jA
references:
- https://gobysec.net/updates#JSOA
---

# 九思OA user_list_3g.jsp 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cz9-KB6oKNyVwlxKEOB0GlLpRf-oQf_em84me9f-70YhrDWiv-r2e8tlSaCcZD7vEvsjHoTDAHgveXiyPKhVLnx7WmCSPEVWEoo7jA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：九思OA
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

九思OA是一款由九思软件开发的办公自动化系统，它基于JAVA语言和J2EE标准，支持多种数据库、中间件、操作系统和浏览器，具有先进性、易用性、易维护性、开放性、扩展性、集成性、安全性、高性能和功能性等特点。九思 OA 系统 user_list_3g.jsp 接口存在 SQL 注入漏洞，攻击者可通过输入恶意 SQL 代码，突破系统原本设定的访问规则，未经授权访问、修改或删除数据库中的各类敏感信息，包括但不限于员工个人资料、企业核心业务数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#JSOA
