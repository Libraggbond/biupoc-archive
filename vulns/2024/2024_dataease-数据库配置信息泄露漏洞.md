---
title: DataEase 数据库配置信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: dataease
product: DataEase
published: '2024-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3lKoTXnt29hTUB3VeKKL8yNYBUrgYOm8jlDxhujWjLhoxFqEBhtC15Qw9IJPI2bZVuOrGFU_ScnzuRLXijtVRZ_hr5Y-
references:
- https://github.com/dataease/dataease/security/advisories/GHSA-8gvx-4qvj-6vv5
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DataEase/DataEase%E5%AD%98%E5%9C%A8%E6%95%B0%E6%8D%AE%E5%BA%93%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF%E6%9A%B4%E9%9C%B2%E6%BC%8F%E6%B4%9E(CVE-2024-30269).md
- https://stack.chaitin.com/vuldb/detail/e5450786-ec74-47cd-b4f5-fb598c6be092
- https://damodev.csdn.net/6886e149bb9d8e0ecec3586f.html
- https://cn-sec.com/archives/3246474.html
- https://damodev.csdn.net/6881fe45bb9d8e0ecec344bc.html
- https://www.exploit-db.com/exploits/52128
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20785
- https://www.ddpoc.com/DVB-2025-8935.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-30269
---

# DataEase 数据库配置信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3lKoTXnt29hTUB3VeKKL8yNYBUrgYOm8jlDxhujWjLhoxFqEBhtC15Qw9IJPI2bZVuOrGFU_ScnzuRLXijtVRZ_hr5Y-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：DataEase
- **收录日期**：2024-04-10
- **PoC 状态**：Not yet public

## 描述

DataEase是一个开源的数据可视化分析工具。用于帮助用户快速分析数据并洞察业务趋势，从而实现业务的改进与优化。 DataEase 2.5.0之前版本存在安全漏洞。攻击者利用该漏洞通过浏览器访问“/de2api/engine/getEngine;.js”路径，可以看到返回的数据库配置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/dataease/dataease/security/advisories/GHSA-8gvx-4qvj-6vv5
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DataEase/DataEase%E5%AD%98%E5%9C%A8%E6%95%B0%E6%8D%AE%E5%BA%93%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF%E6%9A%B4%E9%9C%B2%E6%BC%8F%E6%B4%9E(CVE-2024-30269).md
- https://stack.chaitin.com/vuldb/detail/e5450786-ec74-47cd-b4f5-fb598c6be092
- https://damodev.csdn.net/6886e149bb9d8e0ecec3586f.html
- https://cn-sec.com/archives/3246474.html
- https://damodev.csdn.net/6881fe45bb9d8e0ecec344bc.html
- https://www.exploit-db.com/exploits/52128
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20785
- https://www.ddpoc.com/DVB-2025-8935.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-30269
