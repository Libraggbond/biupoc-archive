---
title: 天锐绿盘云文档安全管理平台存在FastJson反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 天锐绿盾
product: 天锐绿盘云文档安全管理平台
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JV55u4M2SXhidAUbwihEDmYnggiJxwt19iaZhOty_5gf_wVjMJRTXhq-tH3XtnByagA2DRnXcyNzMFUFOHK4ewR93_qEPkKNrb7u45ZIspzlqSzFoDV1QXMFzc-HkTX1EcE
references:
- https://ddpoc.com/DVB-2025-10159.html
- https://ddpoc.com/DVB-2025-10076.html
- https://ddpoc.com/DVB-2025-9888.html
- https://47.114.112.33/DVB-2025-9838.html
- https://github.com/1424306324
- https://www.gm7.org/archives/32778
- https://zone.ci/secarticles/wx/483432.html
- https://cn-sec.com/archives/4452113.html
- https://www.gm7.org/archives/3884
---

# 天锐绿盘云文档安全管理平台存在FastJson反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JV55u4M2SXhidAUbwihEDmYnggiJxwt19iaZhOty_5gf_wVjMJRTXhq-tH3XtnByagA2DRnXcyNzMFUFOHK4ewR93_qEPkKNrb7u45ZIspzlqSzFoDV1QXMFzc-HkTX1EcE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：天锐绿盘云文档安全管理平台
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档安全管理平台存在 FastJson 反序列化漏洞，此漏洞允许攻击者通过发送恶意构造的 JSON数据，触发服务器端的反序列化操作，从而执行任意代码或进行其他恶意行为。这一安全隐患可能导致数据泄露、系统被攻陷或其他严重后果。为防止安全风险，平台应及时修复该漏洞，并强化输入数据的校验和安全防护措施，以保护用户信息和系统的安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10159.html
- https://ddpoc.com/DVB-2025-10076.html
- https://ddpoc.com/DVB-2025-9888.html
- https://47.114.112.33/DVB-2025-9838.html
- https://github.com/1424306324
- https://www.gm7.org/archives/32778
- https://zone.ci/secarticles/wx/483432.html
- https://cn-sec.com/archives/4452113.html
- https://www.gm7.org/archives/3884
