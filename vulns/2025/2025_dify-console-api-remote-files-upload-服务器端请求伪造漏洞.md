---
title: Dify /console/api/remote-files/upload 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: langgenius
product: Dify
published: '2025-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mZszaLy9GXtreo9u0lhmWs1n9HZ5s9Sk6221zxdfJwimOyc63aPtNU2GrR7IsBMW0FtseTyIjSwIJCOaMY73FjGx5lq7ZpQVPewYQvAVmO-7jPErTSFjNJ3ZV2mMq0Y
references:
- https://avd.aliyun.com/detail?id=AVD-2025-56520
- https://cve.imfht.com/detail/CVE-2025-56520
- https://zone.ci/secarticles/wx/479602.html
- https://github.com/langgenius/dify/issues/15185
- https://www.gm7.org/archives/35666
- https://github.com/langgenius/dify/issues/31978
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-29720
- https://nvd.nist.gov/vuln/detail/CVE-2025-29720
- https://huntr.com/bounties/7d3bd575-e121-47a7-8c1d-74026936f5e5
- https://huntr.com/bounties/6c417db1-5e31-49b7-8690-6ee76c03c762
---

# Dify /console/api/remote-files/upload 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mZszaLy9GXtreo9u0lhmWs1n9HZ5s9Sk6221zxdfJwimOyc63aPtNU2GrR7IsBMW0FtseTyIjSwIJCOaMY73FjGx5lq7ZpQVPewYQvAVmO-7jPErTSFjNJ3ZV2mMq0Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：Dify
- **收录日期**：2025-09-19
- **PoC 状态**：Not yet public

## 描述

Dify 是一款开源的、基于大型语言模型（LLM）的应用开发平台。在其特定版本中，部分功能在处理用户提供的URL时，未能对输入进行充分的验证和过滤。这导致攻击者可以构造一个恶意的URL，诱使Dify的后端服务器向其指定的任意内部或外部网络地址发起请求。这种行为构成服务器端请求伪造（SSRF）漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-56520
- https://cve.imfht.com/detail/CVE-2025-56520
- https://zone.ci/secarticles/wx/479602.html
- https://github.com/langgenius/dify/issues/15185
- https://www.gm7.org/archives/35666
- https://github.com/langgenius/dify/issues/31978
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-29720
- https://nvd.nist.gov/vuln/detail/CVE-2025-29720
- https://huntr.com/bounties/7d3bd575-e121-47a7-8c1d-74026936f5e5
- https://huntr.com/bounties/6c417db1-5e31-49b7-8690-6ee76c03c762
