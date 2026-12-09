---
title: 百度 UEditor .net版本 /net/controller.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: baidu
product: UEditor
published: '2024-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l404_QouSMB8wZofgh4F2f2rLePaLa7pvIVANbe6m63zhTDukjhy-JbQ7eocOrz5tdw_ADWWFphbDl6AlgnWRJFt9Nn-S2zQChV45Hkjy5I99Oubv-Eyq37eoOg
references:
- https://gobysec.net/updates#Baidu
---

# 百度 UEditor .net版本 /net/controller.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l404_QouSMB8wZofgh4F2f2rLePaLa7pvIVANbe6m63zhTDukjhy-JbQ7eocOrz5tdw_ADWWFphbDl6AlgnWRJFt9Nn-S2zQChV45Hkjy5I99Oubv-Eyq37eoOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：UEditor
- **收录日期**：2024-06-07
- **PoC 状态**：Not yet public

## 描述

UEditor 是由百度开发的一款开源在线富文本编辑器。它主要用于网页内容编辑，支持丰富的文本编辑功能，并可以轻松集成到各种 Web 应用中。UEditor .net版本 /net/controller.ashx 存在文件上传漏洞，攻击者可以通过该接口上传危险文件，以至于接管服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Baidu
