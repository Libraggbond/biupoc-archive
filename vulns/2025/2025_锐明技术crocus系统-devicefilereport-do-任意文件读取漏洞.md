---
title: 锐明技术Crocus系统 DeviceFileReport.do 任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: 锐明技术Crocus系统
published: '2025-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sbeTyFnX62MhtuCtpaSSqvq5S5ZcH3fjjAxCC-rFwUs5uCA_wbVmKW2b1mjCtLIDbE5ZMNU3NPEXGBpWAbF3WFg7S4bY_ZcvYFa1lVO-p62IoW4LAdada30waGMq65LU
references:
- https://cn-sec.com/archives/5052756.html
- https://www.gm7.org/archives/46864
- https://www.wlaqsys.com/archives/12469
- https://www.ddpoc.com/DVB-2024-7375.html
- https://github.com/leyiang12138/-POC-/tree/main/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F%20DeviceFileReport.do%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://cve.imfht.com/detail/CVE-2025-11914?lang=en
- https://blog.csdn.net/qq_48368964/article/details/141138692
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9FService.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/crocus
- https://vuldb.com/submit/671483
---

# 锐明技术Crocus系统 DeviceFileReport.do 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sbeTyFnX62MhtuCtpaSSqvq5S5ZcH3fjjAxCC-rFwUs5uCA_wbVmKW2b1mjCtLIDbE5ZMNU3NPEXGBpWAbF3WFg7S4bY_ZcvYFa1lVO-p62IoW4LAdada30waGMq65LU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：锐明技术Crocus系统
- **收录日期**：2025-08-12
- **PoC 状态**：Not yet public

## 描述

锐明技术Crocus系统DeviceFileReport.do接口存在任意文件读取漏洞，未经过身份验证的远程攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5052756.html
- https://www.gm7.org/archives/46864
- https://www.wlaqsys.com/archives/12469
- https://www.ddpoc.com/DVB-2024-7375.html
- https://github.com/leyiang12138/-POC-/tree/main/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F%20DeviceFileReport.do%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://cve.imfht.com/detail/CVE-2025-11914?lang=en
- https://blog.csdn.net/qq_48368964/article/details/141138692
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9FService.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/crocus
- https://vuldb.com/submit/671483
