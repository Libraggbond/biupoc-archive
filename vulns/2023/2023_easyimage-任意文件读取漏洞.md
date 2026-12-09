---
title: EasyImage 任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: EasyImage
published: '2023-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5h8l-LdOF1lm4Q9OK3YdmHHDP772ZZmMhwRxHqDBo-b841YVcwieHH1gF86YuaB22i03DyHSopwBXCy1Pw
references:
- https://www.ddpoc.com/DVB-2023-4259.html
---

# EasyImage 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5h8l-LdOF1lm4Q9OK3YdmHHDP772ZZmMhwRxHqDBo-b841YVcwieHH1gF86YuaB22i03DyHSopwBXCy1Pw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：EasyImage
- **收录日期**：2023-04-26
- **PoC 状态**：Not yet public

## 描述

EasyImage是一款简单强大无数据库的PHP图床。支持多文件上传、远程上传、api上传，简单无数据库，直接返回图片url,markdown,bbscode,html等代码。该系统存在任意文件读取，攻击者可获取大量敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4259.html
