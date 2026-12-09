---
title: Seagate多媒体服务器view.py time_stamp参数-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Seagate
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uVNfCY5uhxRc-3T9Oic2wbj8VocP8UXA2LFW1zTEbtWFNA5PA2QdEMz-Z3aFUQjiD7CZrot1IdMvm2bal2QfJu0mdhmY0_1l_j4SEq_LZaVOGJSBmw11ifcy6F5d2No
references:
- https://www.ddpoc.com/DVB-2021-572.html
---

# Seagate多媒体服务器view.py time_stamp参数-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uVNfCY5uhxRc-3T9Oic2wbj8VocP8UXA2LFW1zTEbtWFNA5PA2QdEMz-Z3aFUQjiD7CZrot1IdMvm2bal2QfJu0mdhmY0_1l_j4SEq_LZaVOGJSBmw11ifcy6F5d2No) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Seagate
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Seagate多媒体服务器 【涉及版本】Seagate多媒体服务器 【漏洞描述】希捷多媒体服务器，允许用户轻松访问他们的电影、音乐和照片。且无需身份验证即可访问，默认情况下存在一个公共文件夹，匿名用户可以在其中上传文件。研究发现希捷媒体服务器存在未经身份验证的的远程命令执行，攻击者可以通过访问url为getLogs.psp，参数time_stamp来直接进行远程命令执行，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-572.html
