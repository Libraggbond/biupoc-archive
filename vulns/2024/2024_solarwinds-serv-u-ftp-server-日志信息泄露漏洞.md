---
title: SolarWinds Serv-U FTP Server 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: FTP
published: '2024-05-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oxothJ5zo8Qx0zcl13VOSDZPZ_vxODyXYeg87BOVLtBHGpFnSNxU2ycBHjGRJzzTY5XECDoErpewqInPAV9B2Xe5op6MlkwmzsddGA
references: []
---

# SolarWinds Serv-U FTP Server 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oxothJ5zo8Qx0zcl13VOSDZPZ_vxODyXYeg87BOVLtBHGpFnSNxU2ycBHjGRJzzTY5XECDoErpewqInPAV9B2Xe5op6MlkwmzsddGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：FTP
- **收录日期**：2024-05-04
- **PoC 状态**：Not yet public

## 描述

SolarWinds Serv-U FTP Server是美国SolarWinds公司的一套FTP和MFT文件传输软件。 SolarWinds Serv-U FTP Server 15.4.2及之前版本存在日志信息泄露漏洞，该漏洞源于日志文件路径标签未正确清理，高权限帐户可以使用日志输出覆盖系统上的任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
