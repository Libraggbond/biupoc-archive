---
title: 苏亚星校园管理系统 editxml.asp-任意密码获取漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: 苏亚星校园管理系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-eDSaRLXRXc_cF-YaqhVlh_kwOIJRlxg_MEtH60nkn9eYHfhn1ePiuhXUMzD3blaiebnO_BvzkBQZ_lhKueK2IbxB64y8iFlofgkmDWG5zs7yZZEt04hAEUrew
references:
- https://www.ddpoc.com/DVB-2021-1523.html
---

# 苏亚星校园管理系统 editxml.asp-任意密码获取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-eDSaRLXRXc_cF-YaqhVlh_kwOIJRlxg_MEtH60nkn9eYHfhn1ePiuhXUMzD3blaiebnO_BvzkBQZ_lhKueK2IbxB64y8iFlofgkmDWG5zs7yZZEt04hAEUrew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：苏亚星校园管理系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】苏亚星校园管理系统 【漏洞描述】攻击者可直接下载用户的相关信息，包括网站的绝对路径、用户的登录名、密码、真实姓名、身份证号、电话号码、邮箱、QQ号等。攻击者通过构造特殊URL地址，触发系统web应用程序报错，在回显内容中，获取网站敏感信息。攻击者利用泄漏的敏感信息，获取网站服务器web路径，为进一步攻击提供帮助。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1523.html
