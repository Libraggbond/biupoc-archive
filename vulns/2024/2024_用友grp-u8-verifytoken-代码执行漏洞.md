---
title: 用友GRP-U8 /VerifyToken 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友GRP-U8
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZgUoMIMeulryGthBI8LBDOcpsJrSWBuJhLuwBzIQNXxz-_oLWn9-Spoks6vyOScgMjPeFsKd6FA5-G7FhAQWuGXEM_46s1o
references:
- https://gobysec.net/updates#yonyou-GRP-U8
---

# 用友GRP-U8 /VerifyToken 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZgUoMIMeulryGthBI8LBDOcpsJrSWBuJhLuwBzIQNXxz-_oLWn9-Spoks6vyOScgMjPeFsKd6FA5-G7FhAQWuGXEM_46s1o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友GRP-U8
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8R10行政事业内控管理软件是用友公司专注于国家电子政务事业，基于云计算技术所推出的新一代产品，是我国行政事业财务领域最专业的政府财务管理软件。用友 GRP-U8 R10系列版本 VerifyToken 接口存在低版本fastjson反序列化漏洞，未经身份验证的攻击者可利用此漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#yonyou-GRP-U8
