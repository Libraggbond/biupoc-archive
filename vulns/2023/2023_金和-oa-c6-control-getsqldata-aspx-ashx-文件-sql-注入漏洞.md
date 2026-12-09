---
title: 金和 OA C6/Control/GetSqlData.aspx/.ashx 文件 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,命令执行
vendor: 金和
product: 金和OA C6
published: '2023-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xnsS4cDKfs9Q1nKNdYmuVQWo24zBZu_v3g9uS1w9mFjenbYVDoTi9upDMtgJtWJjODX5hldFnx5Z1MAeisEVflLxfDHCE45jOnvxCxhoDBFlfoLGk82XTVXjJA
references:
- https://gobysec.net/updates#Jinhe
---

# 金和 OA C6/Control/GetSqlData.aspx/.ashx 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xnsS4cDKfs9Q1nKNdYmuVQWo24zBZu_v3g9uS1w9mFjenbYVDoTi9upDMtgJtWJjODX5hldFnx5Z1MAeisEVflLxfDHCE45jOnvxCxhoDBFlfoLGk82XTVXjJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,命令执行
- **影响产品**：金和OA C6
- **收录日期**：2023-08-12
- **PoC 状态**：Not yet public

## 描述

金和网络是专业信息化服务商,为城市监管部门提供了互联网+监管解决方案,为企事业单位提供组织协同OA系统开发平台,电子政务一体化平台,智慧电商平台等服务。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Jinhe
