---
title: 速达软件 V.NET home 文件 存在 Struts2 代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 速达软件V.NET
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XPgRsjaoMJ9HT7AzPNnOB_huGVb4vssDzlz1g7w2bGabdKTVHRCiVJ3iUBM5FEHlaeWg84D7mZ91eSY_gh98xoba42rfZE3piKpVq073F7tVO3CeBgNXEjeJ3g
references:
- https://www.ddpoc.com/DVB-2023-4241.html
- https://github.com/gobysec/GobyVuls/blob/master/CVE-2013-2251.md
- https://cn-sec.com/archives/3984168.html
- https://cn-sec.com/archives/tag/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6
- https://blog.csdn.net/m0_46699477/article/details/130066098
---

# 速达软件 V.NET home 文件 存在 Struts2 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XPgRsjaoMJ9HT7AzPNnOB_huGVb4vssDzlz1g7w2bGabdKTVHRCiVJ3iUBM5FEHlaeWg84D7mZ91eSY_gh98xoba42rfZE3piKpVq073F7tVO3CeBgNXEjeJ3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：速达软件V.NET
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

速达软件管理系统是一套完整的企业业务管理系统，统有机的将企业进货管理、销售管理、仓储管理、财务管理融为一体，有着极好易用性和实用性，全面提升了企业的管理能力和工作效率。速达软件技术（广州）有限公司多款产品存在代码执行漏洞，代码未对用户可控参数做过滤，导致直接带入执行命令和代码，通过漏洞执行恶意构造的语句，执行任意命令或代码。攻击者可在服务器上执行任意命令，读写文件操作等，危害巨大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4241.html
- https://github.com/gobysec/GobyVuls/blob/master/CVE-2013-2251.md
- https://cn-sec.com/archives/3984168.html
- https://cn-sec.com/archives/tag/%E9%80%9F%E8%BE%BE%E8%BD%AF%E4%BB%B6
- https://blog.csdn.net/m0_46699477/article/details/130066098
