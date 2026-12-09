---
title: Trafik API-泄露TLS详情
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: Trafik API
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v_KCDuH5czReF_4BeNHUSaqBGQFVOoRv4w2RIjB2StX1un9MIJwNvSoGqkfSwJjsHE7w
references:
- https://www.ddpoc.com/DVB-2021-672.html
---

# Trafik API-泄露TLS详情

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v_KCDuH5czReF_4BeNHUSaqBGQFVOoRv4w2RIjB2StX1un9MIJwNvSoGqkfSwJjsHE7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Trafik API
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Trafik API 【漏洞描述】Traefik是一款非常流行的开源反向代理和负载平衡产品，当公司使用它并且控制面板暴露到公网时，远程攻击者能够在查询端口8080上后台控制面板的 API。其中的API 端点能导致攻击者询问 Traefik 关于 TLS 设置的详情，甚至是提取公司 TLS 证书密钥的副本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-672.html
