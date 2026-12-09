---
title: 用友U8cloud /u8cuapws/rest/archive/verify SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: ''
published: '2026-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ig_MuY1Zau7r8XFqYL2iEzcaV_OSeNMJ-EPoHTPqzTLCR-QRwp0ziXuoKwue_uCGVkXB9GDCqjPlhGNSXW5w22-UkufFF3GG_4vwxEBazQG6pYsUgQ
references:
- https://gobysec.net/updates#
---

# 用友U8cloud /u8cuapws/rest/archive/verify SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ig_MuY1Zau7r8XFqYL2iEzcaV_OSeNMJ-EPoHTPqzTLCR-QRwp0ziXuoKwue_uCGVkXB9GDCqjPlhGNSXW5w22-UkufFF3GG_4vwxEBazQG6pYsUgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **收录日期**：2026-10-26
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud系统 /u8cuapws/rest/archive/verify 接口处存在SQL注入漏洞。该接口未对传入参数进行有效过滤，未经身份验证的恶意攻击者可构造恶意SQL语句注入执行，获取数据库中的信息，甚至在高权限下写入命令获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
