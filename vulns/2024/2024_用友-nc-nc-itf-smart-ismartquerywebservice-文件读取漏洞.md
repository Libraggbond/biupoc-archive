---
title: 用友 NC /nc.itf.smart.ISmartQueryWebService 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZyCxLlfg8HZPqUU1hsZptKCfzYc7ScTRPxNqHh1sc5AndMEuMYag380CmARr1uMZWPzi20FLDSSIE4iZ0TJXxDOnrfk41E7OXbl3XerdZV_7T6U-4GNtSg
references:
- https://cn-sec.com/archives/2724855.html
- https://cn-sec.com/archives/tag/ismartquerywebservice
- https://www.modb.pro/db/190098
- https://blog.csdn.net/voctor2436/article/details/130848248
- https://www.cnblogs.com/pa0fu/p/18269330
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20NCFindWeb%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
---

# 用友 NC /nc.itf.smart.ISmartQueryWebService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZyCxLlfg8HZPqUU1hsZptKCfzYc7ScTRPxNqHh1sc5AndMEuMYag380CmARr1uMZWPzi20FLDSSIE4iZ0TJXxDOnrfk41E7OXbl3XerdZV_7T6U-4GNtSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.itf.smart.ISmartQueryWebService 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2724855.html
- https://cn-sec.com/archives/tag/ismartquerywebservice
- https://www.modb.pro/db/190098
- https://blog.csdn.net/voctor2436/article/details/130848248
- https://www.cnblogs.com/pa0fu/p/18269330
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20NCFindWeb%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
