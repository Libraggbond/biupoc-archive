---
title: Coremail 邮件系统 /action.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: Coremail
published: '2022-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vou-DuWxp9ybeT-D8A5rwlMrtPnq681G503fjvfw6LRt86vFwF3gCRUfHPSAVD9bNRRqGIqFmQgxxx-IvO3gqvi2gTbHM-VevLH9UYf11wWQP1Qsg_I85Whaj0_vELwyCw
references:
- https://stack.chaitin.com/vuldb/detail/a30849c4-92c2-439a-8987-6586e22bfb4a
---

# Coremail 邮件系统 /action.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vou-DuWxp9ybeT-D8A5rwlMrtPnq681G503fjvfw6LRt86vFwF3gCRUfHPSAVD9bNRRqGIqFmQgxxx-IvO3gqvi2gTbHM-VevLH9UYf11wWQP1Qsg_I85Whaj0_vELwyCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Coremail
- **收录日期**：2022-02-09
- **PoC 状态**：Not yet public

## 描述

Coremail5.05版本存在任意文件上传漏洞，攻击者可以利用该版本内的SSRF漏洞调用本地的adminsvr做到任意文件上传，内容可控。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a30849c4-92c2-439a-8987-6586e22bfb4a
