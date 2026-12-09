---
title: 用友NC IServiceEntryPoint 接口存在XML实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-03-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/APxfQ0yAdgC1mUZZMCCHjZrZotu7g0F67vURsglyhGhya88qLHa6p2sBjSbP_Z45wkNUNm8cNY5QvpLXSjPLvLx0t8_btnT1oEf8Dq4qKr4yRunn9xUc4A
references:
- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/2280072.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://cn-sec.com/archives/3587790.html
- https://cn-sec.com/archives/2517579.html
---

# 用友NC IServiceEntryPoint 接口存在XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/APxfQ0yAdgC1mUZZMCCHjZrZotu7g0F67vURsglyhGhya88qLHa6p2sBjSbP_Z45wkNUNm8cNY5QvpLXSjPLvLx0t8_btnT1oEf8Dq4qKr4yRunn9xUc4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-03-05
- **PoC 状态**：Not yet public

## 描述

用友NC nc.uap.oba.word.webservice.IServiceEntryPoint XXE漏洞，攻击者可构造恶意请求使YonYou NC 请求恶意的XML文档，从而触发XXE，从而可造成敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-IServiceEntryPoint-getResult-xxe.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/2280072.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://cn-sec.com/archives/3587790.html
- https://cn-sec.com/archives/2517579.html
