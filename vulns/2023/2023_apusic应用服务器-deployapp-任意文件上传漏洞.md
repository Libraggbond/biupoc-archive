---
title: Apusic应用服务器 deployApp 任意文件上传漏洞
cve: ''
severity: 严重
type: 信创,文件上传
vendor: 金蝶
product: Apusic应用服务器
published: '2023-07-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V8bxJudsvfFamGX6YvcQvusIe899wwr2yDxGplmkTabPwbt0p6JfTzpGrlPVW9_hW9YxXnGGUBjWsuI334z6QXOFo6UCQDxILy8EbAVMlLBjKxQ
references:
- https://gobysec.net/updates#Kingdee
---

# Apusic应用服务器 deployApp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V8bxJudsvfFamGX6YvcQvusIe899wwr2yDxGplmkTabPwbt0p6JfTzpGrlPVW9_hW9YxXnGGUBjWsuI334z6QXOFo6UCQDxILy8EbAVMlLBjKxQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：信创,文件上传
- **影响产品**：Apusic应用服务器
- **收录日期**：2023-07-13
- **PoC 状态**：Not yet public

## 描述

金蝶Apusic应用服务器是国内第一个遵循J2EE标准的自有知识产权的纯Java应用服务器。金蝶Apusic应用服务器 deployApp 接口存在任意文件上传漏洞，攻击者可通过双斜杠绕过鉴权并上传恶意压缩包接管服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Kingdee
