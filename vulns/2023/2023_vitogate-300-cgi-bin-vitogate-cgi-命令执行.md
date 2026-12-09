---
title: Vitogate 300 /cgi-bin/vitogate.cgi 命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Vitogate
published: '2023-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ewgnvabh5MIq4Ze1C-U0rSJ7StXcrRFdSs7OBt4bdE54tPMtAJOQiAb6VdkCmULIn4tjOzTyAc5el6dmuLm8Eg-CTg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-45852
- https://github.com/Push3AX/vul/blob/main/viessmann/Vitogate300_RCE.md
- https://avd.aliyun.com/detail?id=AVD-2023-45852
- https://blog.csdn.net/xuandao_ahfengren/article/details/141156759
- https://cn-sec.com/archives/2168718.html
- https://www.exploit-db.com/exploits/51887
- https://ask.csdn.net/questions/8940815
- https://github.com/zeroChen00/exp-poc/blob/main/ViessmannVitogateRCE%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2023-45852%EF%BC%89.md
- https://www.zerodayinitiative.com/advisories/ZDI-25-925/
- https://app.opencve.io/cve/?product=vitogate_300&vendor=viessmann
---

# Vitogate 300 /cgi-bin/vitogate.cgi 命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ewgnvabh5MIq4Ze1C-U0rSJ7StXcrRFdSs7OBt4bdE54tPMtAJOQiAb6VdkCmULIn4tjOzTyAc5el6dmuLm8Eg-CTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Vitogate
- **收录日期**：2023-09-28
- **PoC 状态**：Not yet public

## 描述

itogate 300 是用于将 Viessmann LON 连接到 BACnet 或 Modbus 的网关。组件 /cgi-bin/vitogate.cgi 中的问题允许未经身份验证的攻击者绕过身份验证并通过精心设计的请求执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-45852
- https://github.com/Push3AX/vul/blob/main/viessmann/Vitogate300_RCE.md
- https://avd.aliyun.com/detail?id=AVD-2023-45852
- https://blog.csdn.net/xuandao_ahfengren/article/details/141156759
- https://cn-sec.com/archives/2168718.html
- https://www.exploit-db.com/exploits/51887
- https://ask.csdn.net/questions/8940815
- https://github.com/zeroChen00/exp-poc/blob/main/ViessmannVitogateRCE%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2023-45852%EF%BC%89.md
- https://www.zerodayinitiative.com/advisories/ZDI-25-925/
- https://app.opencve.io/cve/?product=vitogate_300&vendor=viessmann
