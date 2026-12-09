---
title: 福建科立讯通信指挥调度平台 api client 接口文件上传漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: 福建科立讯通信指挥调度平台
published: '2024-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g4wex_Q8dALYyWnPSlCyktZp_shgbMJZ2nzEQW0VzKBraZZIUG_vh0KNmmIygkOFBcSHTZvNbrkPdUNyYdf4BJwOGNJ66spzdbC1eoGBt6FrZm3Njr0Chz5r7kpJLh-yyYZazkX7
references:
- https://cloud.tencent.com/developer/article/2440967
- https://www.mhtsec.com/328/
- https://cn-sec.com/archives/2413742.html
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://blog.csdn.net/qq_44905116/article/details/135675773
- https://www.6cloudtech.com/portal/article/index/id/1391.html
- https://gitea.com/Run0nceEx/POC
---

# 福建科立讯通信指挥调度平台 api client 接口文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g4wex_Q8dALYyWnPSlCyktZp_shgbMJZ2nzEQW0VzKBraZZIUG_vh0KNmmIygkOFBcSHTZvNbrkPdUNyYdf4BJwOGNJ66spzdbC1eoGBt6FrZm3Njr0Chz5r7kpJLh-yyYZazkX7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：福建科立讯通信指挥调度平台
- **收录日期**：2024-08-03
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度平台存在文件上传漏洞。此漏洞是由于/api/client/相关接口对用户上传的文件缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2440967
- https://www.mhtsec.com/328/
- https://cn-sec.com/archives/2413742.html
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://blog.csdn.net/qq_44905116/article/details/135675773
- https://www.6cloudtech.com/portal/article/index/id/1391.html
- https://gitea.com/Run0nceEx/POC
