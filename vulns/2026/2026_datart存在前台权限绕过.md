---
title: Datart存在前台权限绕过
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: ''
product: ''
published: '2026-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wPaWQCvTzyGx70ugg24A0N814vpB5CMu6_o0v5q8xtmHAtSmfFLgoYqOKa9jaRo4lEIYFOD6dUjx
references:
- https://www.ddpoc.com/DVB-2026-11905.html
---

# Datart存在前台权限绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wPaWQCvTzyGx70ugg24A0N814vpB5CMu6_o0v5q8xtmHAtSmfFLgoYqOKa9jaRo4lEIYFOD6dUjx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **收录日期**：2026-11-04
- **PoC 状态**：Not yet public

## 描述

Datart存在前台权限绕过，攻击者可以重置任意用户的密码，然后在通过接口/api/v1/viz/import/template进行上传导致反序列化漏洞，进而直接获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11905.html
