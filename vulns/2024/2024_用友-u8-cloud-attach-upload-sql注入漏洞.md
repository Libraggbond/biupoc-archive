---
title: 用友 U8 Cloud attach.upload SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_Q48zTxdKsvZRXB05ch696N8BXpQYYxiHUbOA-ai4c1LbKW5DgmI35SgDj5QmA3_esGdCeecsZSqeYd--Rt0_zFK2uV25w
references:
- https://www.aqtd.com/nd.jsp?id=5364
- https://www.ddpoc.com/DVB-2024-6804.html
- https://cn-sec.com/archives/2724440.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://www.mhtsec.com/309/
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://zhi.oscs1024.com/42753.html
---

# 用友 U8 Cloud attach.upload SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_Q48zTxdKsvZRXB05ch696N8BXpQYYxiHUbOA-ai4c1LbKW5DgmI35SgDj5QmA3_esGdCeecsZSqeYd--Rt0_zFK2uV25w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-03-27
- **PoC 状态**：Not yet public

## 描述

用友U8cloudv1.0-v5.0版本attach.upload存在SQL注入漏洞，攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.aqtd.com/nd.jsp?id=5364
- https://www.ddpoc.com/DVB-2024-6804.html
- https://cn-sec.com/archives/2724440.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://www.mhtsec.com/309/
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://zhi.oscs1024.com/42753.html
