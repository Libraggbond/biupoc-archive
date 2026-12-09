---
title: 大华ICC智能物联网管理平台 /evo-runs/v1.0/receive/response/file 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 大华
product: 大华ICC智能物联网管理平台
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CNPqYqeQkxXYW0U02v_0igSkZH-c8N_iXGs8yOPPOId49GO__nogGv3pCs6bfDrrhkqfgJvoLLXPN6wUNNzHVB-1rNOmfwe0qteWAOTNqNHjptiZatglRMsvNkkVQJLzG6aH155MMzemt_IirelncE7oTjv8Xf4
references:
- https://gobysec.net/updates#
---

# 大华ICC智能物联网管理平台 /evo-runs/v1.0/receive/response/file 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CNPqYqeQkxXYW0U02v_0igSkZH-c8N_iXGs8yOPPOId49GO__nogGv3pCs6bfDrrhkqfgJvoLLXPN6wUNNzHVB-1rNOmfwe0qteWAOTNqNHjptiZatglRMsvNkkVQJLzG6aH155MMzemt_IirelncE7oTjv8Xf4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：大华ICC智能物联网管理平台
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

大华ICC智能物联网管理平台是面向物联网设备提供集中接入、管理与智能分析的综合平台，广泛应用于安防物联网与设备统一管理场景。其接口 /evo-runs/v1.0/receive/response/file 缺乏有效身份验证，攻击者可发送特制 JSON 请求，通过 method=agent.module.log.file 并在 info.list 中指定 path 参数读取任意文件；服务端以 application/zip 附件形式返回，ZIP 内包含目标文件内容。成功利用可获取系统敏感配置与凭证信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
