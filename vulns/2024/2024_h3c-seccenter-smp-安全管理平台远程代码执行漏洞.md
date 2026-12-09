---
title: H3C SecCenter SMP 安全管理平台远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: H3C SecCenter SMP安全管理平台
published: '2024-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qYqDz3LyFZDcTi_6fmNDqdgSWaSrLdFTYMfldaruYYotgZsJ1kmR5mhQeQoIlRi8NOyUWRxxGWG47RDPI1t2UhTBZdYtTE10gd4sdr69GgRPrAofelMf
references:
- https://stack.chaitin.com/vuldb/detail/a323ac28-272d-4d41-804e-faa2ec88dde4
- https://www.secevery.com/toBugInfo?id=1864231893694464002
- https://zhiliao.h3c.com/questions/dispcont/276975
- https://zhiliao.h3c.com/theme/details/227748
- https://avd.aliyun.com/detail?id=AVD-2025-5157
- https://www.secevery.com/toBugInfo?id=1821852340949524481
- https://www.sentinelone.com/vulnerability-database/cve-2025-5162/
- https://github.com/advisories/GHSA-6fcw-f9h4-4hxg
- https://cve.imfht.com/detail/CVE-2025-5157?lang=en
- https://cve.imfht.com/detail/CVE-2025-5162?lang=en
- https://www.cisa.gov/news-events/bulletins/sb25-153
---

# H3C SecCenter SMP 安全管理平台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qYqDz3LyFZDcTi_6fmNDqdgSWaSrLdFTYMfldaruYYotgZsJ1kmR5mhQeQoIlRi8NOyUWRxxGWG47RDPI1t2UhTBZdYtTE10gd4sdr69GgRPrAofelMf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：H3C SecCenter SMP安全管理平台
- **收录日期**：2024-12-04
- **PoC 状态**：Not yet public

## 描述

H3C SecCenter SMP（Security Manager Platform，安全业务管理平台）是一个负责网络安全业务的独立平台。SMP 能够对网络中的防火墙、入侵防御安全设备进行统一管理，并适应各种网络规模需求，为部署于各关键位置的安全设备提供集中的安全策略管理与控制，且能直观地为实时事件监控和综合分析攻击等各种安全事件提供丰富的统计报告。H3C SecCenter SMP 安全管理平台存在远程代码执行漏洞，攻击者可利用该漏洞上传Webshell，进而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a323ac28-272d-4d41-804e-faa2ec88dde4
- https://www.secevery.com/toBugInfo?id=1864231893694464002
- https://zhiliao.h3c.com/questions/dispcont/276975
- https://zhiliao.h3c.com/theme/details/227748
- https://avd.aliyun.com/detail?id=AVD-2025-5157
- https://www.secevery.com/toBugInfo?id=1821852340949524481
- https://www.sentinelone.com/vulnerability-database/cve-2025-5162/
- https://github.com/advisories/GHSA-6fcw-f9h4-4hxg
- https://cve.imfht.com/detail/CVE-2025-5157?lang=en
- https://cve.imfht.com/detail/CVE-2025-5162?lang=en
- https://www.cisa.gov/news-events/bulletins/sb25-153
