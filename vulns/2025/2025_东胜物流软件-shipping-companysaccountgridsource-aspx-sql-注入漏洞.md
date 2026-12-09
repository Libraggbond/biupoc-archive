---
title: 东胜物流软件 /Shipping/CompanysAccountGridSource.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2025-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G0zdRUMw-qsh26dNvi7-cYj__Sx2fpzUHevzkV2a1sYJ0UFAkM6mdgiFECFLsJMDiK6Stl9iF_JFdVjvdErsaF2wXnec1AWzHT19HAkjQXuNb4WecreTCZ7we3hA0c4XN13ijSgpCg
references:
- https://mrxn.net/jswz/dongsheng-Shipping-CompanysAccountGridSource-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.gm7.org/archives/37537
- https://security.zone.ci/secarticles/wx/492672.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/dongsheng-Attributes-AttributeGridSource-sqli.html
- https://kdniao.csdn.net/69e747090a2f6a37c5a14e11.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-41183
---

# 东胜物流软件 /Shipping/CompanysAccountGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G0zdRUMw-qsh26dNvi7-cYj__Sx2fpzUHevzkV2a1sYJ0UFAkM6mdgiFECFLsJMDiK6Stl9iF_JFdVjvdErsaF2wXnec1AWzHT19HAkjQXuNb4WecreTCZ7we3hA0c4XN13ijSgpCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2025-01-10
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。该公司初创于2004年11月（前身为青岛景宏物流信息技术有限公司），专注于航运物流相关环节的产品和服务。东胜物流信息管理系统货代版采用MS-SQLserver大型数据库，结合B/S+C/S的程序架构，流程简捷、严密、灵活，功能强大。具有良好的口碑和广泛的覆盖率。东胜物流软件 CompanysAccountGridSource.aspx&nbsp; 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用&nbsp;SQL&nbsp;注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-Shipping-CompanysAccountGridSource-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.gm7.org/archives/37537
- https://security.zone.ci/secarticles/wx/492672.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/dongsheng-Attributes-AttributeGridSource-sqli.html
- https://kdniao.csdn.net/69e747090a2f6a37c5a14e11.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-41183
