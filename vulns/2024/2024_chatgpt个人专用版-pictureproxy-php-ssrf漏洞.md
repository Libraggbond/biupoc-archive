---
title: ChatGPT个人专用版 pictureproxy.php SSRF漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: ChatGPT
published: '2024-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gNdmBPFqSSVTnoYvKDiPxU8AZvuJlqo5qBZUb-s0Tg4L33PbQN3jgQUsbZc4iMhCGI9-t-4V48QRADsfLTiMzj5sb-lvpO2Y88UY2dM
references:
- https://stack.chaitin.com/vuldb/detail/194b2c51-ca2b-4027-92ae-807d9c73d376
---

# ChatGPT个人专用版 pictureproxy.php SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gNdmBPFqSSVTnoYvKDiPxU8AZvuJlqo5qBZUb-s0Tg4L33PbQN3jgQUsbZc4iMhCGI9-t-4V48QRADsfLTiMzj5sb-lvpO2Y88UY2dM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：ChatGPT
- **收录日期**：2024-03-19
- **PoC 状态**：Not yet public

## 描述

ChatGPT是一个基于OpenAI ChatGPT项目API的可视化界面站点。 ChatGPT f9f4bbc版本存在安全漏洞，该漏洞源于存在服务器请求伪造（SSRF）漏洞。攻击者可利用该漏洞通过向urlparameter注入特制的URL来迫使应用程序执行任意请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/194b2c51-ca2b-4027-92ae-807d9c73d376
