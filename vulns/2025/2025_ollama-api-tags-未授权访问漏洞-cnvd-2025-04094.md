---
title: Ollama /api/tags 未授权访问漏洞（CNVD-2025-04094）
cve: ''
severity: 高危
type: 未授权访问
vendor: ollama
product: Ollama
published: '2025-03-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LTPZDGpDdJHDogvMdIzXO4wGEdLxQgauCbn4poD-Kbxf6OnxxexfOY1mrRyOn7QePSDBEoy5Hgf50Ymle4YDR91YNYha90stI3L7Fcy6xpikDq6wWlU
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-CNVD-2025-04094.md
- https://blog.nsfocus.net/cnvd-2025-04094/
- https://blog.csdn.net/m0_46699477/article/details/145995489
- https://github.com/KzNight/CNVD-2025-04094-ollama_unauth
- https://blog.csdn.net/quiet/article/details/153811269
- https://github.com/PstarSec/AI-Ollama
- https://cn-sec.com/archives/3898723.html
- https://cloud.tencent.com/developer/article/2653713
- https://adg.csdn.net/694cf5c95b9f5f31781aacdd.html
- https://www.51cto.com/aigc/4358.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-04094
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
---

# Ollama /api/tags 未授权访问漏洞（CNVD-2025-04094）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LTPZDGpDdJHDogvMdIzXO4wGEdLxQgauCbn4poD-Kbxf6OnxxexfOY1mrRyOn7QePSDBEoy5Hgf50Ymle4YDR91YNYha90stI3L7Fcy6xpikDq6wWlU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Ollama
- **收录日期**：2025-03-03
- **PoC 状态**：Not yet public

## 描述

Ollama 是一个开源的大语言模型（LLM）运行环境和工具集，旨在帮助开发者轻松部署、管理和使用模型（如 DeepSeek 等）。近期互联网披露，如果 Ollama 直接暴露服务端口（默认为 11434）于公网，并且未启用身份认证机制，远程攻击者可以在未授权的情况下访问其高危接口。攻击者可能通过未授权的接口访问敏感数据、滥用资源或篡改系统配置，进一步扩大攻击范围。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/Ollama-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-CNVD-2025-04094.md
- https://blog.nsfocus.net/cnvd-2025-04094/
- https://blog.csdn.net/m0_46699477/article/details/145995489
- https://github.com/KzNight/CNVD-2025-04094-ollama_unauth
- https://blog.csdn.net/quiet/article/details/153811269
- https://github.com/PstarSec/AI-Ollama
- https://cn-sec.com/archives/3898723.html
- https://cloud.tencent.com/developer/article/2653713
- https://adg.csdn.net/694cf5c95b9f5f31781aacdd.html
- https://www.51cto.com/aigc/4358.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-04094
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
