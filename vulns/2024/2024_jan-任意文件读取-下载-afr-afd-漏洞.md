---
title: Jan 任意文件读取/下载(AFR/AFD) 漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: homebrew
product: Jan
published: '2024-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WqlHypB7I1nDxJDnjo80I5EBbKczjYKsd_AhLXOlZTSAY_irZihjgGcya_uUJLtaj4mn4-aMiGEzpn_ajydexQjUTSGUvJLT
references:
- https://www.ddpoc.com/DVB-2024-7054.html
---

# Jan 任意文件读取/下载(AFR/AFD) 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WqlHypB7I1nDxJDnjo80I5EBbKczjYKsd_AhLXOlZTSAY_irZihjgGcya_uUJLtaj4mn4-aMiGEzpn_ajydexQjUTSGUvJLT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Jan
- **收录日期**：2024-05-07
- **PoC 状态**：Not yet public

## 描述

Jan是 ChatGPT 的开源替代品，可在您的计算机上 100%离线运行。Jan的API接口readFileSync未过滤参数，导致存在任意文件读/下载漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7054.html
