---
title: Salia PLCC nwcheckexec.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: Salia PLCC
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uUT336seB2xo00KkdYJYGCmvvTMih0oj8Rcfs5_kUdt2cA4Wg8AsUX03Sl6ASb9VK7L-C_4qOdESoMM6XEtOoN427x79647a
references:
- https://mrxn.net/jswz/salia-nwcheckexec-dest-topic-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_80115097/article/details/139805460
- https://www.hnitns.com/index.php?id=180
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2023-46359).md
- https://cve.imfht.com/detail/CVE-2025-3882?lang=en
- https://ddpoc.com/DVB-2025-9290.html
- https://mrxn.net/tag/rce/page/4
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# Salia PLCC nwcheckexec.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uUT336seB2xo00KkdYJYGCmvvTMih0oj8Rcfs5_kUdt2cA4Wg8AsUX03Sl6ASb9VK7L-C_4qOdESoMM6XEtOoN427x79647a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：Salia PLCC
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

Salia PLCC 的 eCHARGE系列提供适用于家庭、企业和公共场所的智能电动汽车充电解决方案，具备高效充电、动态负载管理和光伏系统集成等功能的充电站。其充电管理系统nwcheckexec.php 存在命令执行漏洞，未授权攻击者可利用该漏洞在设备上执行任意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/salia-nwcheckexec-dest-topic-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2301_80115097/article/details/139805460
- https://www.hnitns.com/index.php?id=180
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/Salia/Salia%20PLCC%20cPH2%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2023-46359).md
- https://cve.imfht.com/detail/CVE-2025-3882?lang=en
- https://ddpoc.com/DVB-2025-9290.html
- https://mrxn.net/tag/rce/page/4
- https://github.com/Mr-xn/Penetration_Testing_POC
