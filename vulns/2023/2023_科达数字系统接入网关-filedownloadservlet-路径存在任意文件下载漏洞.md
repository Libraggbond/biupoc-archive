---
title: 科达数字系统接入网关 /FileDownloadServlet 路径存在任意文件下载漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 科达
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ba_VAoQ3_3jnltlAfqP6isLx9gA-2rrVLY5aX9wyYZ2F-CV__a3VRND_AKBzu71IQh3BMzghn1-EKQCWvGde31A8VIcYUEbG9MSkXr9N5b2V_FFW9hpjcTxwWNGW4mn1y31oHwlE7pGvFRTSBtRWcJ8gw
references: []
---

# 科达数字系统接入网关 /FileDownloadServlet 路径存在任意文件下载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ba_VAoQ3_3jnltlAfqP6isLx9gA-2rrVLY5aX9wyYZ2F-CV__a3VRND_AKBzu71IQh3BMzghn1-EKQCWvGde31A8VIcYUEbG9MSkXr9N5b2V_FFW9hpjcTxwWNGW4mn1y31oHwlE7pGvFRTSBtRWcJ8gw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：科达
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

KEDACOM 数字系统接入网关是苏州科达科技股份有限公司开发的一款网关设备。 KEDACOM 数字系统接入网关 /gatewayweb/FileDownloadServlet 的filePath参数存在任意文件读取漏洞，攻击者通过../目录穿越来可以读取服务器任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
