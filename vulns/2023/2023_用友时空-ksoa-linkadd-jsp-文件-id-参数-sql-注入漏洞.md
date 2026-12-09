---
title: 用友时空 KSOA linkadd.jsp 文件 id 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2023-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mPF1nPUoVVcq38nqiwzAX4XJMkn1QhCCKVfE6jkbmBXkbo2gNe3em2M5E_gYyvn4q01j9APvk7mb0USEiD2nR7iPDmW7d9Flovbrnhgp9dh6cbtO3mppn7EY
references:
- https://gobysec.net/updates#Yonyou
---

# 用友时空 KSOA linkadd.jsp 文件 id 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mPF1nPUoVVcq38nqiwzAX4XJMkn1QhCCKVfE6jkbmBXkbo2gNe3em2M5E_gYyvn4q01j9APvk7mb0USEiD2nR7iPDmW7d9Flovbrnhgp9dh6cbtO3mppn7EY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2023-09-07
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是一款企业级应用性能管理（APM）软件，旨在为企业提供应用程序的性能监测和管理服务，帮助企业及时识别和解决应用程序的性能问题，提升应用程序的质量和稳定性。该软件在 linkadd.jsp 文件的参数 id 处存在 SQL 注入漏洞，攻击者可以利用该漏洞获取数据库中的信息，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
