---
title: TomatoCMS任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: TomatoCMS
published: '2010-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QPhyRPqLDvJZ6fSdJ-UQ7MXNRCQD1CODSZ1onPfb7r3fCsgQ6hDw-T2ZDAF_MFWjb8mnzy1Si0EWht9m
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-1514
- https://qkl.seebug.org/appdir/TomatoCMS
- https://cve.cert.hr/?vendor=tomatocms
- https://seclists.org/fulldisclosure/2010/Jun/
- https://www.cnvd.org.cn/flaw/flawListByManu/56415
---

# TomatoCMS任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QPhyRPqLDvJZ6fSdJ-UQ7MXNRCQD1CODSZ1onPfb7r3fCsgQ6hDw-T2ZDAF_MFWjb8mnzy1Si0EWht9m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：TomatoCMS
- **收录日期**：2010-06-15
- **PoC 状态**：Not yet public

## 描述

TomatoCMS是一款开源的内容管理系统。 TomatoCMS 2.0.6以及早期版本存在未限制文件上传漏洞。具有某些权限的远程认证用户可以借助未明目录中的对一个文件的直接请求上传图形文件，执行任意的PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-1514
- https://qkl.seebug.org/appdir/TomatoCMS
- https://cve.cert.hr/?vendor=tomatocms
- https://seclists.org/fulldisclosure/2010/Jun/
- https://www.cnvd.org.cn/flaw/flawListByManu/56415
