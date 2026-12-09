---
title: 用友U8 CRM /ajax/getufvouchdata.php getAffectAttr SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 用友
product: 用友U8 CRM
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-LjVazjnoTGn-UPpYG3NU7wZDn1a-XEnpMOSfY2QnD0kLAdAalKgErjvTxxTlBY5W-x_5d5TW84EvS2WGisCrEhST02M_mLzLimz0j0yxZ1hWimJlCZBhDjW3KI
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3486768.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://ddpoc.com/DVB-2024-8496.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
---

# 用友U8 CRM /ajax/getufvouchdata.php getAffectAttr SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-LjVazjnoTGn-UPpYG3NU7wZDn1a-XEnpMOSfY2QnD0kLAdAalKgErjvTxxTlBY5W-x_5d5TW84EvS2WGisCrEhST02M_mLzLimz0j0yxZ1hWimJlCZBhDjW3KI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：用友U8 CRM
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM 客户关系管理系统是一款专业的企业级CRM软件，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。用友 U8 CRM客户关系管理系统 /ajax/getufvouchdata.php 文件getAffectAttr方法存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3486768.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://ddpoc.com/DVB-2024-8496.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
