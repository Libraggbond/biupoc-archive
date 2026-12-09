---
title: 深信服运维安全管理系统 portal_login 远程命令执行漏洞
cve: ''
severity: 严重
type: 命令注入
vendor: 深信服
product: 深信服运维安全管理系统
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AnpoesmgR8TOYya27EirnP4KpYf0jtjVVJDsGOZUjGDncebry7SVey_YerhYLGgzMP9tfTDyDzPDYnDb8agfzyHNEzhEqW0EjUcZnXm0m6lgpcXAe43s2_PK1MWkyCOYq_M
references:
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://www.sentinelone.com/vulnerability-database/cve-2025-12916/
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
- https://github.com/master-abc/cve/issues/14
- https://cve.imfht.com/detail/CVE-2025-15502?lang=en
- https://vuldb.com/submit/736524
- https://blog.csdn.net/murphysec/article/details/149082475
---

# 深信服运维安全管理系统 portal_login 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AnpoesmgR8TOYya27EirnP4KpYf0jtjVVJDsGOZUjGDncebry7SVey_YerhYLGgzMP9tfTDyDzPDYnDb8agfzyHNEzhEqW0EjUcZnXm0m6lgpcXAe43s2_PK1MWkyCOYq_M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统接口 portal_login 未对传入的参数进行校验，导致在堡垒机设备服务器执行任意命令，可写入webshell获取服务器远程控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://www.sentinelone.com/vulnerability-database/cve-2025-12916/
- https://mrxn.net/jswz/sangfor-osm-system-portal_login-rce.html
- https://github.com/master-abc/cve/issues/14
- https://cve.imfht.com/detail/CVE-2025-15502?lang=en
- https://vuldb.com/submit/736524
- https://blog.csdn.net/murphysec/article/details/149082475
