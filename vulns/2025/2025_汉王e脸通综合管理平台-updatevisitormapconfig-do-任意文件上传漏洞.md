---
title: 汉王e脸通综合管理平台 updateVisitorMapConfig.do 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NNSZeMZpe5z5EGGLwSg3nafA65JMQocQiYgZPr-yjk_tXN9yPko2QjC5h9lmPDSkdEdKUM11jeVhCDdWy5b192AaViQmR0em4Wm02viHEtkryeCFE1oAoyvdafk1zZ_84VpyLw_etteiU1cURA
references:
- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4420167.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2025-9606.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
---

# 汉王e脸通综合管理平台 updateVisitorMapConfig.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NNSZeMZpe5z5EGGLwSg3nafA65JMQocQiYgZPr-yjk_tXN9yPko2QjC5h9lmPDSkdEdKUM11jeVhCDdWy5b192AaViQmR0em4Wm02viHEtkryeCFE1oAoyvdafk1zZ_84VpyLw_etteiU1cURA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台/updateVisitorMapConfig.do接口存在任意文件上传漏洞。攻击者可在无需认证的情况下，通过向该接口上传恶意文件，实现任意文件上传，进而可能导致远程代码执行或服务器被控制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4420167.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2025-9606.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
