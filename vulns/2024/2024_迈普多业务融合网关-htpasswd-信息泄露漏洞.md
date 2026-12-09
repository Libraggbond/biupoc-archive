---
title: 迈普多业务融合网关 /.htpasswd 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露,HW-2024
vendor: ''
product: 迈普多业务融合网关
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wk3MdqVwuRQwYMSRpi6MhtbEHxi8TzXCAFZImYYZmshUHB6LYaFgYsjd61DpSJ7qCrn5woWS8oSHjGPGvFVzT0eNmU5gV0Dap7u-2DTogHDq6A8h
references: []
---

# 迈普多业务融合网关 /.htpasswd 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wk3MdqVwuRQwYMSRpi6MhtbEHxi8TzXCAFZImYYZmshUHB6LYaFgYsjd61DpSJ7qCrn5woWS8oSHjGPGvFVzT0eNmU5gV0Dap7u-2DTogHDq6A8h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,HW-2024
- **影响产品**：迈普多业务融合网关
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

迈普多业务融合网关是一款高性能的网络设备，但在其管理界面中，存在一个名为 /.htpasswd/ 的文件泄露漏洞。该漏洞导致攻击者可以获取到设备的.htpasswd文件，从而获取管理员账号和密码，进而控制整个网络设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
