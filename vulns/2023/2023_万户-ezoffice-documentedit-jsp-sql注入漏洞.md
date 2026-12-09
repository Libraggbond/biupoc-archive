---
title: 万户 ezOFFICE DocumentEdit.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户ezOFFICE
published: '2023-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vKkiP2qfyiNVekVUP2kBVy_K00EyIGri-pg7KjXyVKY7FbGlZ4uK8e8HPDXLVPyMmzH5xnonFX7uL4LuHD7sd27dKMyny1k5ng
references:
- https://www.ddpoc.com/DVB-2023-5168.html
---

# 万户 ezOFFICE DocumentEdit.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vKkiP2qfyiNVekVUP2kBVy_K00EyIGri-pg7KjXyVKY7FbGlZ4uK8e8HPDXLVPyMmzH5xnonFX7uL4LuHD7sd27dKMyny1k5ng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户ezOFFICE
- **收录日期**：2023-09-25
- **PoC 状态**：Not yet public

## 描述

万户 ezOFFICE 是面向政府组织及企事业单位的协同办公平台, DocumentEdit.jsp存在SQL注入漏洞,由于'DocumentID'参数缺乏过滤，允许攻击者利用漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5168.html
