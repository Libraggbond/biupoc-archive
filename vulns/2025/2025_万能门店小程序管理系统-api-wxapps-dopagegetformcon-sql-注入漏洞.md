---
title: 万能门店小程序管理系统 /api/wxapps/doPageGetFormCon SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 万能门店小程序管理系统
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Bv_FOI0dGvSU3QT-Vh8TKN2rX0ow8jGLOBAhWyvkvEtvwEtrCPTOeb8r3JIkjT_VYo4ru22QMDs_EujR55IpET2KFK1-g73op40cYlPgthKdj_mJJn30wfFjan6iPNh_CXqSejoG4dVuA
references:
- https://mrxn.net/jswz/api-wxapps-doPageGetFormCon-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/3425031.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://www.wlaqsys.com/archives/13026
---

# 万能门店小程序管理系统 /api/wxapps/doPageGetFormCon SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Bv_FOI0dGvSU3QT-Vh8TKN2rX0ow8jGLOBAhWyvkvEtvwEtrCPTOeb8r3JIkjT_VYo4ru22QMDs_EujR55IpET2KFK1-g73op40cYlPgthKdj_mJJn30wfFjan6iPNh_CXqSejoG4dVuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序管理系统
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

万能门店小程序管理系统是一款功能强大的工具，旨在为各行业商家提供线上线下融合的全方位解决方案。是一个集成了会员管理和会员营销两大核心功能的综合性平台。它支持多行业使用，通过后台一键切换版本，满足不同行业商家的个性化需求。该系统采用轻量后台，搭载高效服务器，确保小程序运行流畅，提升用户体验。万能门店小程序管理系统 /api/wxapps/doPageGetFormCon 存在 SQL 注入漏洞，攻击者可通过该漏洞获取数据库中的敏感信息，甚至可能进一步控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-doPageGetFormCon-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/3425031.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://www.wlaqsys.com/archives/13026
