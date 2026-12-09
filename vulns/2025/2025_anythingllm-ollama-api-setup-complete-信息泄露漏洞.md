---
title: AnythingLLM Ollama /api/setup-complete 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露,AI
vendor: ''
product: AnythingLLM
published: '2025-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zrvFYacrl_um1dVwSPAqc1hnH0XMJo8mcbg0yW3xMjE9RuDeyLQXt8hDxANK0JYCoctienkiBIB9UBjPP1uVrw3e6KM6waRfXR8DGGv7uJIlAhzq
references:
- https://securitylab.github.com/advisories/GHSL-2025-056_AnythingLLM/
- https://github.com/Mintplex-Labs/anything-llm/security/advisories/GHSA-7hpg-6pc7-cx86
- https://www.tenable.com/plugins/was/114390
- https://www.tenablecloud.cn/plugins/was/114390
- https://www.51cto.com/article/839969.html
- https://www.gm7.org/archives/19653
- https://github.com/Mintplex-Labs/anything-llm/security/advisories/GHSA-gm94-qc2p-xcwf
- https://nvd.nist.gov/vuln/detail/CVE-2024-6842
- https://avd.aliyun.com/detail?id=AVD-2024-6842
---

# AnythingLLM Ollama /api/setup-complete 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zrvFYacrl_um1dVwSPAqc1hnH0XMJo8mcbg0yW3xMjE9RuDeyLQXt8hDxANK0JYCoctienkiBIB9UBjPP1uVrw3e6KM6waRfXR8DGGv7uJIlAhzq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,AI
- **影响产品**：AnythingLLM
- **收录日期**：2025-05-30
- **PoC 状态**：Not yet public

## 描述

AnythingLLM是一款支持用户通过本地语言模型（LLM）进行个性化训练的工具。在配置使用Ollama时，认证令牌可能通过未认证的/api/setup-complete端点以明文形式暴露给未授权用户，导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://securitylab.github.com/advisories/GHSL-2025-056_AnythingLLM/
- https://github.com/Mintplex-Labs/anything-llm/security/advisories/GHSA-7hpg-6pc7-cx86
- https://www.tenable.com/plugins/was/114390
- https://www.tenablecloud.cn/plugins/was/114390
- https://www.51cto.com/article/839969.html
- https://www.gm7.org/archives/19653
- https://github.com/Mintplex-Labs/anything-llm/security/advisories/GHSA-gm94-qc2p-xcwf
- https://nvd.nist.gov/vuln/detail/CVE-2024-6842
- https://avd.aliyun.com/detail?id=AVD-2024-6842
