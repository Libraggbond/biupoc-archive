---
title: 腾达路由器 /goform/getStatus 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: 腾达路由器
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VnYg0ZPHe3RUwuIOUrY4a-ZKY1kE1G45I6fljTH4021WibK4irI03OTPBnGrJRz65UB2Hxm5xB7dTcU9mmO-rb24IHGXMEt4sRlQwiPTVidCbdSgEI6PNrDs5w
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/Tenda-leakage.yaml
- https://talosintelligence.com/vulnerability_reports/TALOS-2025-2167
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-20157
- https://zone.ci/secarticles/wx/490292.html
- https://cn-sec.com/archives/4960143.html
- https://www.gm7.org/archives/35262
- https://security.zone.ci/secarticles/wx/491259.html
---

# 腾达路由器 /goform/getStatus 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VnYg0ZPHe3RUwuIOUrY4a-ZKY1kE1G45I6fljTH4021WibK4irI03OTPBnGrJRz65UB2Hxm5xB7dTcU9mmO-rb24IHGXMEt4sRlQwiPTVidCbdSgEI6PNrDs5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：腾达路由器
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

腾达Tenda全球领先的网络通讯设备供应商 产品涵盖以太网、无线局域网、宽带接入、电力线通信,在既有的传输、交换、路由等主要核心领域外,正逐步进入移动互联网终端、数字家庭、网络安全等领域。 Tenda Wireless Router存在信息泄漏漏洞，攻击者可以通过此漏洞获取用户网络信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/Tenda-leakage.yaml
- https://talosintelligence.com/vulnerability_reports/TALOS-2025-2167
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-20157
- https://zone.ci/secarticles/wx/490292.html
- https://cn-sec.com/archives/4960143.html
- https://www.gm7.org/archives/35262
- https://security.zone.ci/secarticles/wx/491259.html
