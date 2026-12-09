---
title: 企业微信 /cgi-bin/gateway/agentinfo 接口存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: 企业微信
published: '2023-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eotDGvZusxMykkLcepX8FGvuceUjculHeb8mNepv8cQyfwSgaQK5oyWpgn-YcgLR0aoVLg8KN520uFi3Fyw3lB2jZfMi9x7nSUfSTNigFywCwfL2ULxKqtHQcUtrYw
references:
- https://stack.chaitin.com/vuldb/detail/746ba950-8bcb-4c2e-9704-b2338332e8f9
---

# 企业微信 /cgi-bin/gateway/agentinfo 接口存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eotDGvZusxMykkLcepX8FGvuceUjculHeb8mNepv8cQyfwSgaQK5oyWpgn-YcgLR0aoVLg8KN520uFi3Fyw3lB2jZfMi9x7nSUfSTNigFywCwfL2ULxKqtHQcUtrYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：企业微信
- **收录日期**：2023-08-12
- **PoC 状态**：Not yet public

## 描述

企业微信某接口未授权情况下可直接获取企业微信secret等敏感信息，可导致企业微信全量数据被获取，文件获取、使用企业微信轻应用对内发送钓鱼文件和链接等风险

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/746ba950-8bcb-4c2e-9704-b2338332e8f9
