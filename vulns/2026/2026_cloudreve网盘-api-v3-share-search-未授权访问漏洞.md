---
title: Cloudreve网盘 /api/v3/share/search 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Cloudreve
published: '2026-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lcs8LpkTy9CLEdJ-Dt_dzECne0P30HuA_H-5V9eIAOMnbyDOeShE0ho3c7V1zTmR7gMn4J_jCTM_pQO5QqkNNhA4NlVCcmf170dv9XSVUT2o2vTjiw
references:
- https://gobysec.net/updates#
---

# Cloudreve网盘 /api/v3/share/search 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lcs8LpkTy9CLEdJ-Dt_dzECne0P30HuA_H-5V9eIAOMnbyDOeShE0ho3c7V1zTmR7gMn4J_jCTM_pQO5QqkNNhA4NlVCcmf170dv9XSVUT2o2vTjiw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Cloudreve
- **收录日期**：2026-07-03
- **PoC 状态**：Not yet public

## 描述

Cloudreve是一款开源网盘系统，提供文件存储、分享与管理等功能，常用于个人与团队文件管理场景。Cloudreve /api/v3/share/search 接口存在未授权访问漏洞，攻击者可在未登录的情况下直接调用该接口搜索共享文件信息，并结合返回结果进一步下载相关文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
