---
title: 契约锁 /captcha/%2e%2e/template/html/add 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 契约锁
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mkWuWw8B67abnD3Iz3x83HOO2rSsC7yr2xNycvAtf8MH35niH2wx3DCNQLsl5sIDE5rdXkDPuTyUb_evNuIPAYaCJwqqWuA-H9VNAU6b1LwJ7zdxMgBw
references:
- https://gobysec.net/updates#QiYueSuo
---

# 契约锁 /captcha/%2e%2e/template/html/add 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mkWuWw8B67abnD3Iz3x83HOO2rSsC7yr2xNycvAtf8MH35niH2wx3DCNQLsl5sIDE5rdXkDPuTyUb_evNuIPAYaCJwqqWuA-H9VNAU6b1LwJ7zdxMgBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：契约锁
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

契约锁是一款数字化可信基础服务平台，为组织提供“数字身份、电子签章、印章管控以及数据存证服务”于一体的数字化可信基础解决方案。契约锁 /captcha/%2e%2e/template/html/add 存在命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#QiYueSuo
