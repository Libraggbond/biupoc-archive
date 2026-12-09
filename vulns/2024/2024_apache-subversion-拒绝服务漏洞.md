---
title: Apache Subversion 拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: apache
product: Apache Subversion
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VMx7iT1lcfb5dnmDhur9slNfWK_wEOxyKid0TcFrL4GblwYsYV093R0FpB-5Ys0O5B0-n5mgs1Wh2XAxXA
references: []
---

# Apache Subversion 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VMx7iT1lcfb5dnmDhur9slNfWK_wEOxyKid0TcFrL4GblwYsYV093R0FpB-5Ys0O5B0-n5mgs1Wh2XAxXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：Apache Subversion
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

Apache Subversion的mod_authz_svn Apache HTTPD模块存在空指针解引用漏洞，该漏洞是由于当服务器使用带有AuthzSVNReposRelationAccessFile选项的存储库内的authz规则时，服务器不能正确处理不存在的存储库URL造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
