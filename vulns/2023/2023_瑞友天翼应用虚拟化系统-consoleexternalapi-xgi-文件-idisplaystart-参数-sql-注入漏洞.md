---
title: 瑞友天翼应用虚拟化系统 ConsoleExternalApi.XGI 文件 iDisplayStart 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DkRNcQSL1OabAAX3D0pE__WpO_OHfGm6bk8249HluA_dR2dpFRvrOIiukdOxDoahwEvzwueFXNi35wFtV1TPWA3saZ9ayqzkTiaWXQ2ZPcFoeElHIYyeNLKB6eioP7Ngq_K-WDlindOCR8F9ftF5tL3LcafsAZrgsoEsl7AsMyg
references:
- https://gobysec.net/updates#Realor
---

# 瑞友天翼应用虚拟化系统 ConsoleExternalApi.XGI 文件 iDisplayStart 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DkRNcQSL1OabAAX3D0pE__WpO_OHfGm6bk8249HluA_dR2dpFRvrOIiukdOxDoahwEvzwueFXNi35wFtV1TPWA3saZ9ayqzkTiaWXQ2ZPcFoeElHIYyeNLKB6eioP7Ngq_K-WDlindOCR8F9ftF5tL3LcafsAZrgsoEsl7AsMyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统是基于服务器计算架构的应用虚拟化平台，它将用户各种应用软件集中部署到瑞友天翼服务集群，客户端通过WEB即可访问经服务器上授权的应用软件，实现集中应用、远程接入、协同办公等。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Realor
