---
title: XMDNS 命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: XMDNS
published: '2023-06-12 16:19:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s_Q6STaaHYdnH6inESIsc--CPqA1Ow1eiIg0qgUyBUrK8gtW4_OabR5loMwbDjAXeS5F
references:
- https://comwrg.github.io/1000php/bugs/wooyun-2016-0168096.html
- https://139.196.136.194/nonvd/list?page=184
- https://zone.ci/e/tags/?tagname=CNVD-2021-37434
- https://github.com/emadshanab/Goby_POC10
- https://github.com/emadshanab/goby-poc
- https://www.cnblogs.com/cute-puli/p/14754088.html
- https://forum.90sec.com/t/topic/1659
- https://nosec.org/m/share/4754.html
- https://cloud.tencent.com/developer/article/2118394
- https://cn.t00ls.com/articles-61040.html
---

# XMDNS 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s_Q6STaaHYdnH6inESIsc--CPqA1Ow1eiIg0qgUyBUrK8gtW4_OabR5loMwbDjAXeS5F) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：XMDNS
- **收录日期**：2023-06-12 16:19:23
- **PoC 状态**：Not yet public

## 描述

XMDNS中的一个命令执行漏洞，可能导致攻击者在服务器端任意执行代码，编写后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://comwrg.github.io/1000php/bugs/wooyun-2016-0168096.html
- https://139.196.136.194/nonvd/list?page=184
- https://zone.ci/e/tags/?tagname=CNVD-2021-37434
- https://github.com/emadshanab/Goby_POC10
- https://github.com/emadshanab/goby-poc
- https://www.cnblogs.com/cute-puli/p/14754088.html
- https://forum.90sec.com/t/topic/1659
- https://nosec.org/m/share/4754.html
- https://cloud.tencent.com/developer/article/2118394
- https://cn.t00ls.com/articles-61040.html
