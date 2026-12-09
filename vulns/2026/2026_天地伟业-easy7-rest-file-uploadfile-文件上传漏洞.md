---
title: 天地伟业 Easy7 /rest/file/uploadFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 天地伟业
product: 天地伟业Easy7
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d67SQXbu7DK9FkTGuf581JeVpn1--gcUnmFRk-5NWMfIfCcefjeRFOE4kmFEcBtw3ZsQtambZVRY0Q5DxIQwjHlYohUlq7c9R7mjlic62ClbmSOlNrM
references:
- https://mrxn.net/jswz/easy7-rest-file-uploadFile-rce.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://www.gm7.org/archives/88607
- https://mrxn.net/jswz/easy7-rest-file-uploadIdsHttpFile-rce.html
- https://mrxn.net/jswz/easy7-rest-file-deleteFile.html
- https://cve.imfht.com/detail/CVE-2026-3797
---

# 天地伟业 Easy7 /rest/file/uploadFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d67SQXbu7DK9FkTGuf581JeVpn1--gcUnmFRk-5NWMfIfCcefjeRFOE4kmFEcBtw3ZsQtambZVRY0Q5DxIQwjHlYohUlq7c9R7mjlic62ClbmSOlNrM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天地伟业Easy7
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

天地伟业 Easy7 /rest/file/uploadFile 接口在文件上传过程中，未对上传文件的类型、扩展名及内容进行充分的安全校验与过滤，导致攻击者可以上传包含恶意代码的JSP等WebShell文件。该漏洞可导致攻击者完全控制服务器，窃取敏感数据或作为进一步内网渗透的跳板，利用门槛低且危害极大，建议相关单位立即排查并修复此高危漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-rest-file-uploadFile-rce.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://www.gm7.org/archives/88607
- https://mrxn.net/jswz/easy7-rest-file-uploadIdsHttpFile-rce.html
- https://mrxn.net/jswz/easy7-rest-file-deleteFile.html
- https://cve.imfht.com/detail/CVE-2026-3797
