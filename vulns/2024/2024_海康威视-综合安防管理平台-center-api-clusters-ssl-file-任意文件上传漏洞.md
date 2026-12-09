---
title: 海康威视-综合安防管理平台 /center/api/clusters/ssl/file 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 海康威视
product: 海康威视
published: '2024-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UQ9BI7CqhSR_M5uu0DGQdLRF5rX6iQ1AJ11zCj731LqA2T2U-647vVTR1Q5rvdOpIL4NNoqTywBpnHUHC0VY45G8IPEv2XQa52Sf4g2oglM1irA5cCTY_dBdbMVDhPHlNGBbR8ycwAgDvPmsyOXbcIauJf4Sep0
references: []
---

# 海康威视-综合安防管理平台 /center/api/clusters/ssl/file 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UQ9BI7CqhSR_M5uu0DGQdLRF5rX6iQ1AJ11zCj731LqA2T2U-647vVTR1Q5rvdOpIL4NNoqTywBpnHUHC0VY45G8IPEv2XQa52Sf4g2oglM1irA5cCTY_dBdbMVDhPHlNGBbR8ycwAgDvPmsyOXbcIauJf4Sep0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：海康威视
- **收录日期**：2024-02-26
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
