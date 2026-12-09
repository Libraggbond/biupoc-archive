---
title: pb-cms shiro 反序列化漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: apache
product: pb cms
published: '2024-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RePgjCoXKSoennx863on4j0q-qN-mEnQCBL8Eq9mu7IvpAkKkX2A457zq3tBwspBCbHK9qf4XWQ
references:
- https://www.ddpoc.com/DVB-2024-6304.html
---

# pb-cms shiro 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RePgjCoXKSoennx863on4j0q-qN-mEnQCBL8Eq9mu7IvpAkKkX2A457zq3tBwspBCbHK9qf4XWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：pb cms
- **收录日期**：2024-02-28
- **PoC 状态**：Not yet public

## 描述

pb-cms 是一款瀑布内容管理系统，采用 SpringBoot + Apache Shiro + Mybatis Plus + Thymeleaf实现的内容管理系统(附带权限管理)。pb-cms v2.0.1及之前的版本存在 shiro 反序列化漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6304.html
