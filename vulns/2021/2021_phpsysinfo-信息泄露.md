---
title: PHPsysinfo-信息泄露
cve: ''
severity: 低危
type: 信息泄漏
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j1BUwrRHqB0bedgB3eCn7c_pwuhAIhjmV7virzv0Hqdpg3EPgzNe_oMVxrzHVcNI
references:
- https://www.ddpoc.com/DVB-2021-1353.html
---

# PHPsysinfo-信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j1BUwrRHqB0bedgB3eCn7c_pwuhAIhjmV7virzv0Hqdpg3EPgzNe_oMVxrzHVcNI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】PHPsysinfo 【漏洞描述】phpSysInfo是一个能够显示主机系统信息的PHP脚本。包括：主机名，所用操作系统及内核版本，计算机运行时间，CPU，内存，SCSI设备，IDE设备，PCI设备和网络适配器，硬盘使用情况等信息。其未授权访问导致泄露系统信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1353.html
