---
title: 汉王e脸通综合管理平台 /manage/visitorMapConfig/updateVisitorMapConfig.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aW2G5ZAW0TDM_32sqcG1cbP-mi6ZSjD3yqZZrfsh2KgQmqXFWvtvdLifVJBPjlm36T3P0kJrbwCIb9iXPSIGDPoAhKGZy7UkwJZ6a9rd8KQYpd_LpSxViVEKBYXe71HbgzfgGf4GgzGEIBc6DbHTjQ6CAZw
references:
- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4420167.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
---

# 汉王e脸通综合管理平台 /manage/visitorMapConfig/updateVisitorMapConfig.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aW2G5ZAW0TDM_32sqcG1cbP-mi6ZSjD3yqZZrfsh2KgQmqXFWvtvdLifVJBPjlm36T3P0kJrbwCIb9iXPSIGDPoAhKGZy7UkwJZ6a9rd8KQYpd_LpSxViVEKBYXe71HbgzfgGf4GgzGEIBc6DbHTjQ6CAZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台存在任意文件写入漏洞，攻击者可以通过向/manage/visitorMapConfig/updateVisitorMapConfig.do接口发送特制的请求，上传恶意文件并执行，从而实现远程代码执行（RCE）。该漏洞可能导致服务器被完全控制，敏感信息泄露或系统崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-updateVisitorMapConfig-upload-rce.html
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4420167.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
