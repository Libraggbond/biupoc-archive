---
title: 用友U8 Cloud /servlet/~iufo/nc.itf.iufo.mobilereport.data.KeyWordDetailReportQuery SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z43poO_xKABwLNRMwMM-nZFg2s6NIF6YlLRJBSAPCyVmPreL8xjo44PVSCpKsAV4S7yEcrIpGq8raj74At8OBVgCD88q4gAWIkkE1zQB35p4JtDFO7UlGlf2ameui3qGH3lV3oiK2xblanPcmrGs9KX5Q8D2qKVr3w
references:
- https://gobysec.net/updates#Yongyou
---

# 用友U8 Cloud /servlet/~iufo/nc.itf.iufo.mobilereport.data.KeyWordDetailReportQuery SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z43poO_xKABwLNRMwMM-nZFg2s6NIF6YlLRJBSAPCyVmPreL8xjo44PVSCpKsAV4S7yEcrIpGq8raj74At8OBVgCD88q4gAWIkkE1zQB35p4JtDFO7UlGlf2ameui3qGH3lV3oiK2xblanPcmrGs9KX5Q8D2qKVr3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

用友U8cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型、集团型企业，提供企业级云ERP整体解决方案。用友U8 Cloud KeyWordDetailReportQuery接口存在SQL注入漏洞，由于用友GRP-U8未对用户的输入进行有效的过滤，直接将其拼接进了SQL查询语句中，导致系统出现SQL注入漏洞，进一步利用可造成主机失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yongyou
