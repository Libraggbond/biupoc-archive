---
title: BladeX企业级开发平台 /api/blade-system/menu/list SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: BladeX企业级开发平台
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qall8AcjI0Ly7lnSaAXK8iB5LuxHg8y5EBRGf_5k8naJdHFpJ94Kw9ydMPnp9lm0l2I00mIp4hr4KtDGpTgXmmtcFQfcQaIfvDfO1c6Ieb3WIZeODWffRpseU5Yb1Wj7eg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-8023
- https://blog.csdn.net/qq_48368964/article/details/142888751
- https://avd.aliyun.com/detail?id=AVD-2024-8023
- https://www.ddpoc.com/DVB-2024-7596.html
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fusual%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3063208.html
- https://cloud.tencent.com/developer/article/2396262
- https://sns.bladex.cn/q-12294.html
- https://cvefeed.io/vuln/detail/CVE-2024-8023
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2024-8023
---

# BladeX企业级开发平台 /api/blade-system/menu/list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qall8AcjI0Ly7lnSaAXK8iB5LuxHg8y5EBRGf_5k8naJdHFpJ94Kw9ydMPnp9lm0l2I00mIp4hr4KtDGpTgXmmtcFQfcQaIfvDfO1c6Ieb3WIZeODWffRpseU5Yb1Wj7eg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：BladeX企业级开发平台
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

BladeX企业级开发平台的&nbsp;/api/blade-system/menu/list 接口存在SQL注入漏洞，攻击者可以通过该漏洞执行恶意的SQL语句，进而获取、修改或删除数据库中的数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-8023
- https://blog.csdn.net/qq_48368964/article/details/142888751
- https://avd.aliyun.com/detail?id=AVD-2024-8023
- https://www.ddpoc.com/DVB-2024-7596.html
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fusual%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3063208.html
- https://cloud.tencent.com/developer/article/2396262
- https://sns.bladex.cn/q-12294.html
- https://cvefeed.io/vuln/detail/CVE-2024-8023
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2024-8023
