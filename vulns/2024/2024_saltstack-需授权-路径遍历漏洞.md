---
title: Saltstack 需授权 路径遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: saltstack
product: Saltstack
published: '2024-06-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0qEMwQNv7PF82gVR_OARygKYElgqVhcyD90TziJ0Snb0tjFJ7OAAlNrEFMd1C5Y-_EhKbiiNpDV_R_rCvD3JYZE
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11612
---

# Saltstack 需授权 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0qEMwQNv7PF82gVR_OARygKYElgqVhcyD90TziJ0Snb0tjFJ7OAAlNrEFMd1C5Y-_EhKbiiNpDV_R_rCvD3JYZE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Saltstack
- **收录日期**：2024-06-29
- **PoC 状态**：Not yet public

## 描述

SaltStack Salt 存在路径遍历漏洞，可以构造一个特殊设计的 URL，从而导致 Salt 文件服务器中的目录遍历漏洞，恶意用户通过这个路径遍历漏洞获取服务器文件系统中的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11612
