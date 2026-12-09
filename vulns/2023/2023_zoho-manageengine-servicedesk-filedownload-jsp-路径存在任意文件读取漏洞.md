---
title: ZOHO ManageEngine ServiceDesk /FileDownload.jsp 路径存在任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Gin
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8X1O9yf19epESJNHEhTMUF3IKNIpst1QOrTY8Y43Hz5PHOsk7R0wEqIIQXdPf8s73f35zesBD_oV7x1OsPGG9B9uCMAljxG6Ak_vI-LUhIOKXeBxROa-Prqax6kmpA_SkVc8QKipP1np_qw5bShd
references: []
---

# ZOHO ManageEngine ServiceDesk /FileDownload.jsp 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8X1O9yf19epESJNHEhTMUF3IKNIpst1QOrTY8Y43Hz5PHOsk7R0wEqIIQXdPf8s73f35zesBD_oV7x1OsPGG9B9uCMAljxG6Ak_vI-LUhIOKXeBxROa-Prqax6kmpA_SkVc8QKipP1np_qw5bShd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Gin
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

ManageEngine ServiceDesk Plus是卓豪旗下IT运维管理软件 此模块利用ManageEnginen ServiceDesk Plus build 9110及以下版本中存在未经身份验证的路径遍历漏洞。 该模块将检索文件系统中的任何文件，其权限与支持中心Plus正在运行的权限相同。在Windows上，可以用系统权限读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
