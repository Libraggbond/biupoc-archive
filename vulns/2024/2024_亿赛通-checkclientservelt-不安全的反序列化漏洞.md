---
title: 亿赛通 CheckClientServelt 不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: 亿赛通CheckClientServelt
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S4umVhLjRFDXGobQnN7dxr4_e7xSSHgJwJs78BLXL6qCtj-pqzbnviCi-VqCOqE1WOVL-5LcNIMOpulxFGNWNuSvQ6m7JDEe1Iop1mcR2sz2oC6LnV0
references:
- https://www.secevery.com/toBugInfo?id=1759781539190845441
- https://cn-sec.com/archives/2504724.html
- https://www.ddpoc.com/DVB-2024-6076.html
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
---

# 亿赛通 CheckClientServelt 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S4umVhLjRFDXGobQnN7dxr4_e7xSSHgJwJs78BLXL6qCtj-pqzbnviCi-VqCOqE1WOVL-5LcNIMOpulxFGNWNuSvQ6m7JDEe1Iop1mcR2sz2oC6LnV0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：亿赛通CheckClientServelt
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

亿赛通 XStream组件中存在不安全的反序列化漏洞。该漏洞是由于CheckClientServelt接口对用户输入验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1759781539190845441
- https://cn-sec.com/archives/2504724.html
- https://www.ddpoc.com/DVB-2024-6076.html
- https://gist.github.com/akkuman/61d9c82ba250c83f05e1b1c9d35e27be
