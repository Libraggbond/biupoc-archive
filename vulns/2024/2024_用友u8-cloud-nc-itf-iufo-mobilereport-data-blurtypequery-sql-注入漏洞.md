---
title: 用友U8 Cloud /nc.itf.iufo.mobilereport.data.BlurTypeQuery SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WNh9_sfdW8_OdNDVT-dABYiborfHy8UQukeqYvThCUcrpCh28cFo13tr_7lsQkahMqh1EjvX681vbMD0f1LGLTSfIwfA4yN5g5Bn-SjB618q-8zJNiCdI5k1IYi4XbPCUaM3m9M
references:
- https://cn-sec.com/archives/2532465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8%20Cloud-KeyWordReportQuery%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://download.csdn.net/blog/column/12564481/135848299
- https://deded.de/archives/5de9725f-6640-4220-81b9-aa21b6700b98
- https://www.4awl.net/13689.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
---

# 用友U8 Cloud /nc.itf.iufo.mobilereport.data.BlurTypeQuery SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WNh9_sfdW8_OdNDVT-dABYiborfHy8UQukeqYvThCUcrpCh28cFo13tr_7lsQkahMqh1EjvX681vbMD0f1LGLTSfIwfA4yN5g5Bn-SjB618q-8zJNiCdI5k1IYi4XbPCUaM3m9M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。&nbsp;用友U8 Cloud BlurTypeQuery接口处存在SQL注入漏洞，未授权的攻击者可通过此漏洞获取数据库权限，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2532465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8%20Cloud-KeyWordReportQuery%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://download.csdn.net/blog/column/12564481/135848299
- https://deded.de/archives/5de9725f-6640-4220-81b9-aa21b6700b98
- https://www.4awl.net/13689.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
