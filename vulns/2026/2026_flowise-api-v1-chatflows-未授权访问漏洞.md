---
title: Flowise /api/v1/chatflows 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: flowise
product: ''
published: '2026-09-29'
poc: Public
language: http
source: https://gobysec.net/updates#
biupoc_url: https://poc.biu.life/ti/Rh8z-DSEerPewH2VxO6uIJeroohEdowZ-bVVdsVdadZ3pALjFJEeEyuYEUIOdENEvD-xfKEJVpb-DUyuMtIVAmK5QlrafpC2
references:
- https://gobysec.net/updates#
---

# Flowise /api/v1/chatflows 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rh8z-DSEerPewH2VxO6uIJeroohEdowZ-bVVdsVdadZ3pALjFJEeEyuYEUIOdENEvD-xfKEJVpb-DUyuMtIVAmK5QlrafpC2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **收录日期**：2026-09-29
- **PoC 状态**：Public

## 描述

Flowise 是 FlowiseAI 开发的开源低代码 LLM 应用构建平台（GitHub 约 55k star），提供拖拽式可视化编排、聊天流（Chatflow）管理与大模型集成能力，广泛用于企业 AI 应用与智能体搭建场景。其 /api/v1/chatflows 接口在未启用认证的部署中可被未授权访问，接口直接返回包含聊天流配置（flowData）与部署状态（deployed）的 JSON 列表，泄露可视化 LLM 聊天流定义、组件节点、模型与集成配置及内部命名等信息，并可为后续攻击提供侦察基础。

## PoC

```http
GET /api/v1/chatflows HTTP/1.1
Host:
```

独立文件：[`pocs/2026/2026_flowise-api-v1-chatflows-未授权访问漏洞.http`](../../pocs/2026/2026_flowise-api-v1-chatflows-未授权访问漏洞.http)


## 参考链接

- https://gobysec.net/updates#
