---
title: Wifi-soft UniBox controller /tools/download_csv.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: ''
product: Wifi-soft UniBox
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NFKjs1DyxkkhLZHl6DmXeXd0ZqeP6MER2m99YZjnwqgMz8dwoZCIA7bCMdG6-LW_VdpRvJt6v_DHPo4yOIBSRNc97Fhs5eus5GtK6b0oFXbSNvvj1c8k0JXBpIFrmW5uXQ
references:
- https://cn-sec.com/archives/4615103.html
- https://nosec.org/m/share/5887.html
- https://www.gm7.org/archives/32778
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/tag/download_csv-php
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_629.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
---

# Wifi-soft UniBox controller /tools/download_csv.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NFKjs1DyxkkhLZHl6DmXeXd0ZqeP6MER2m99YZjnwqgMz8dwoZCIA7bCMdG6-LW_VdpRvJt6v_DHPo4yOIBSRNc97Fhs5eus5GtK6b0oFXbSNvvj1c8k0JXBpIFrmW5uXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：Wifi-soft UniBox
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

Wifi-soft UniBox Controller 是一种多功能网络控制器，主要设计用于管理和盈利公共 Wi-Fi 网络。/tools/download_csv.php存在文件读取漏洞，该漏洞允许低权限用户通过路径遍历泄露系统上的敏感文件，包括环境变量、日志文件和用户数据，可能导致敏感信息泄露和进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4615103.html
- https://nosec.org/m/share/5887.html
- https://www.gm7.org/archives/32778
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/tag/download_csv-php
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_629.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
