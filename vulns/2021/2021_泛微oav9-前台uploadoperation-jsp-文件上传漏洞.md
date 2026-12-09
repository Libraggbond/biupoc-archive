---
title: 泛微OAV9 前台uploadOperation.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 泛微
product: 泛微OA
published: '2021-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YEwFrPDuV9XjhKV4l0g8bWjoFSsFRLKcP35gJ_5ckz6-K_GwBNQWe8nPxk54wIuObeWe8eke5NBIjQH5SEB4dL40rbbs47iJ3tS5dpnoznm64Q
references:
- https://www.ddpoc.com/DVB-2021-2409.html
---

# 泛微OAV9 前台uploadOperation.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YEwFrPDuV9XjhKV4l0g8bWjoFSsFRLKcP35gJ_5ckz6-K_GwBNQWe8nPxk54wIuObeWe8eke5NBIjQH5SEB4dL40rbbs47iJ3tS5dpnoznm64Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：泛微OA
- **收录日期**：2021-04-28
- **PoC 状态**：Not yet public

## 描述

泛微OA/page/exportImport/uploadOperation.jsp存在任意文件上传漏洞。攻击者可通过上传WebShell文件，黑客可以获取系统权限等，从而控制整个服务器：获取数据、修改数据、删除数据等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2409.html
