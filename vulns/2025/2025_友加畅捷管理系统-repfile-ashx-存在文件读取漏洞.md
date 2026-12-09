---
title: 友加畅捷管理系统 RepFile.ashx 存在文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VXtIXH9IKnTQbOws8fFp_AdTCbD5uzDShti5EXjTu1Eh19w5SmH5sUpnktj8cO_QWXzE43AjyCu3o_Mp78PKRBUfT_McE-Ohbfw0Nm-kj3_bvV6rG4OURqU
references:
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://www.gm7.org/archives/19722
- https://cn-sec.com/archives/4673779.html
- https://www.gm7.org/archives/18690
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://www.wlaqsys.com/archives/12854
- https://cn-sec.com/archives/4791342.html
---

# 友加畅捷管理系统 RepFile.ashx 存在文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VXtIXH9IKnTQbOws8fFp_AdTCbD5uzDShti5EXjTu1Eh19w5SmH5sUpnktj8cO_QWXzE43AjyCu3o_Mp78PKRBUfT_McE-Ohbfw0Nm-kj3_bvV6rG4OURqU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-11-10
- **PoC 状态**：Not yet public

## 描述

成都友加畅捷科技有限公司的 U+畅捷 是一款面向 中小企业 的 企业管理软件，主要提供 财务、进销存、ERP等相关功能，帮助小微企业实现数字化管理。友加畅捷管理系统 RepFile.ashx 接口存在文件读取漏洞,攻击者可获取系统配置文件信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- https://www.gm7.org/archives/19722
- https://cn-sec.com/archives/4673779.html
- https://www.gm7.org/archives/18690
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://www.wlaqsys.com/archives/12854
- https://cn-sec.com/archives/4791342.html
