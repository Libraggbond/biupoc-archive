---
title: 万能门店小程序管理系统 /api/wxapps/doPageindexCop SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 万能门店小程序管理系统
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UN2R8w5B8zpfp9c50X2OcAJLDSmmb3eDaRA6NqmrJ1TcFiocBL_WH9roVABkU0QY6kD4e1HOfWwhDwRpw0q-8K397wmlXm52U4lzgLtV5OAvrypIJLXXrpOgxYPqZD77euFLnwp0CjY
references:
- https://mrxn.net/jswz/api-wxapps-doPageindexCop-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/api-wxapps-doPagemycoupon-sqli.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://cn-sec.com/archives/3870314.html
---

# 万能门店小程序管理系统 /api/wxapps/doPageindexCop SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UN2R8w5B8zpfp9c50X2OcAJLDSmmb3eDaRA6NqmrJ1TcFiocBL_WH9roVABkU0QY6kD4e1HOfWwhDwRpw0q-8K397wmlXm52U4lzgLtV5OAvrypIJLXXrpOgxYPqZD77euFLnwp0CjY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序管理系统
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

万能门店小程序管理系统是一款功能强大的工具，旨在为各行业商家提供线上线下融合的全方位解决方案。是一个集成了会员管理和会员营销两大核心功能的综合性平台。它支持多行业使用，通过后台一键切换版本，满足不同行业商家的个性化需求。该系统采用轻量后台，搭载高效服务器，确保小程序运行流畅，提升用户体验。万能门店小程序管理系统 /api/wxapps/doPageindexCop 存在 SQL 注入漏洞，攻击者可通过该漏洞获取数据库中的敏感信息，甚至可能进一步控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-doPageindexCop-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/api-wxapps-doPagemycoupon-sqli.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://cn-sec.com/archives/3870314.html
