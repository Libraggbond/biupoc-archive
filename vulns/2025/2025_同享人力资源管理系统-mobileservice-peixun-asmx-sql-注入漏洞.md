---
title: 同享人力资源管理系统 /MobileService/PeiXun.asmx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: ''
product: 同享人力资源管理系统
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vubuay5LBV-tAU7DMT8O6bKGQpfTk7O-jUod93kGrSxNI1FcQ8Ani-_Ef8nsD81hTJqmaJ0E4ncqItorg_CB9uxqUaIGU7SiR6XnjSsOl8xLs8u7zWXycYepuNXFOFz_eaH4anw
references:
- https://www.oscs1024.com/hd/MPS-4wxn-zd37
- https://ddpoc.com/DVB-2026-11178.html
- https://www.gm7.org/archives/97699
- https://cn-sec.com/archives/5220454.html
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://ddpoc.com/
- https://blog.csdn.net/weixin_45790890/article/details/141137476
---

# 同享人力资源管理系统 /MobileService/PeiXun.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vubuay5LBV-tAU7DMT8O6bKGQpfTk7O-jUod93kGrSxNI1FcQ8Ani-_Ef8nsD81hTJqmaJ0E4ncqItorg_CB9uxqUaIGU7SiR6XnjSsOl8xLs8u7zWXycYepuNXFOFz_eaH4anw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：同享人力资源管理系统
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

同享人力资源管理系统是一款企业人力资源管理平台。该漏洞存在于 /MobileService/PeiXun.asmx 接口中，攻击者可以通过构造恶意的SQL语句注入到empId参数中，进而获取数据库中的敏感信息或执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oscs1024.com/hd/MPS-4wxn-zd37
- https://ddpoc.com/DVB-2026-11178.html
- https://www.gm7.org/archives/97699
- https://cn-sec.com/archives/5220454.html
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://ddpoc.com/
- https://blog.csdn.net/weixin_45790890/article/details/141137476
