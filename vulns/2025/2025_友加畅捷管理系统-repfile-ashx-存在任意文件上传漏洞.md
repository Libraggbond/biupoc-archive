---
title: 友加畅捷管理系统 RepFile.ashx 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FC-Qbik76l4hD__6yRcEQpYGVVzm2uJXQxPBL_HC0o57Txn9VskBeDA65eb1bBJotokvvnViJ-1R8YFOxdD2u3M8cBMJu8QXfPPcx_bW5YGO2lfESzH2wmL3yB8fHxU
references:
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://www.ddpoc.com/DVB-2025-10444.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://cn-sec.com/archives/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/8
---

# 友加畅捷管理系统 RepFile.ashx 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FC-Qbik76l4hD__6yRcEQpYGVVzm2uJXQxPBL_HC0o57Txn9VskBeDA65eb1bBJotokvvnViJ-1R8YFOxdD2u3M8cBMJu8QXfPPcx_bW5YGO2lfESzH2wmL3yB8fHxU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-12-09
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统中的 `RepFile.ashx`接口存在任意文件上传漏洞，该漏洞允许攻击者通过上传恶意文件，可能执行未授权的代码或植入后门，从而对服务器造成严重威胁。这种缺乏对文件类型和内容的有效校验的情况，可能导致敏感信息泄露和系统被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-upload-rce.html
- https://www.ddpoc.com/DVB-2025-10444.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://cn-sec.com/archives/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/8
