---
title: 富通天下外贸ERP /JoinfApp/EMail/UploadEmailAttr 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,命令执行
vendor: ''
product: 富通天下外贸ERP
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fzlMFBtvDzFKmlYRU08ZB4u0V6Uep05SUJq7JP4CBc8udQqx-r8tTJ58CDyYd5O-VpmMEAuWYd2laFgV7e_UiGVmvUbxN9KgHKVoHQO8daepvbtnWNDhyHjgPOB0YvqUdmwD
references:
- https://gobysec.net/updates#Futong_World-ERP
---

# 富通天下外贸ERP /JoinfApp/EMail/UploadEmailAttr 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fzlMFBtvDzFKmlYRU08ZB4u0V6Uep05SUJq7JP4CBc8udQqx-r8tTJ58CDyYd5O-VpmMEAuWYd2laFgV7e_UiGVmvUbxN9KgHKVoHQO8daepvbtnWNDhyHjgPOB0YvqUdmwD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,命令执行
- **影响产品**：富通天下外贸ERP
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

富通天下外贸ERP是一款专为外贸行业量身定制的企业资源计划软件。富通天下外贸ERP UploadEmailAttr接口存在任意文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门,获取服务器权限,进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Futong_World-ERP
