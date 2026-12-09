---
title: 通天星CMSV6 /point_manage/merge SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,文件上传
vendor: ''
product: 通天星CMSV6
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RnsoLpt8aKakEyL9yukOIgrToqPsl29_xOV-YMaCczo5FunAQjGqJUa-LCwMDkEgv4qgew3qMyqxfNHI4HLo1LvIwYY6zB_VrdDuYT4Z
references:
- https://gobysec.net/updates#Babelstar
---

# 通天星CMSV6 /point_manage/merge SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RnsoLpt8aKakEyL9yukOIgrToqPsl29_xOV-YMaCczo5FunAQjGqJUa-LCwMDkEgv4qgew3qMyqxfNHI4HLo1LvIwYY6zB_VrdDuYT4Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,文件上传
- **影响产品**：通天星CMSV6
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6广泛应用于公交车、出租车、物流车等商用车辆，以及警车、消防车等特种车辆，提高车辆安全性和管理效率，帮助用户了解车辆运行情况，提供有效证据支持事故调查和纠纷解决。通天星CMSV6系统的 /point_manage/merge 接口的name参数存在 SQL 注入漏洞。攻击者可通过输入恶意 SQL 代码，写入恶意的可执行jsp文件，在服务器中任意执行系统命令。攻击者利用此漏洞可能会导致系统中的敏感数据泄露、系统文件篡改、恶意代码执行、信息泄露以及系统权限提升等严重危害，为确保系统和数据安全，需要及时修复漏洞、加强系统安全防护措施。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Babelstar
