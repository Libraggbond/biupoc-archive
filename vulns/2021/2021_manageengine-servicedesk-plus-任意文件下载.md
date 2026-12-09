---
title: ManageEngine ServiceDesk Plus-任意文件下载
cve: ''
severity: 低危
type: 任意文件下载
vendor: ''
product: Gin
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GDY1Jo2NDAJkg8H7_GOKGm8R7sbw3wwStEUORNnjdkxj76vGtNueAe-au32SzrtMvrg1xp3TYVEjB2wpCoK1uqadUTfhZrtIUw
references:
- https://www.ddpoc.com/DVB-2021-400.html
---

# ManageEngine ServiceDesk Plus-任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GDY1Jo2NDAJkg8H7_GOKGm8R7sbw3wwStEUORNnjdkxj76vGtNueAe-au32SzrtMvrg1xp3TYVEjB2wpCoK1uqadUTfhZrtIUw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件下载
- **影响产品**：Gin
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ManageEngine ServiceDesk Plus 【漏洞描述】 ManageEngine ServiceDeskPlus是卓豪旗下IT运维管理软件，此模块利用ManageEnginen ServiceDesk Plus build9110及以下版本中存在未经身份验证的路径遍历漏洞。该模块将检索文件系统中的任何文件，其权限与支持中心Plus正在运行的权限相同。在Windows上，可以用系统权限读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-400.html
