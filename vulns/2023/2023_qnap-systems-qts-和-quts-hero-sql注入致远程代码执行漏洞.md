---
title: QNAP Systems QTS 和 QuTS hero SQL注入致远程代码执行漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: QTS QuTS hero
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/auYp38H5sPhWm9XpxZkUvT9E-K_UeAvAIsh1-c-KWPBEnvKHUPEg25wShx2JUMZOUKPVHEK2qly5IolSvQ0ieltVpDcK-yKadR8vfHTi4sXGSaYd0B12pGY7ByQTsQ
references:
- https://www.qnap.com/en/security-advisory/qsa-25-45
- https://nvd.nist.gov/vuln/detail/CVE-2025-62849
- https://juejin.cn/post/7585021315691986954
- https://cloud.tencent.com/developer/article/2604210
- https://www.sentinelone.com/vulnerability-database/cve-2025-62849/
- https://www.secrss.com/articles/51499
- https://zhuanlan.zhihu.com/p/603961121
- https://blog.nsfocus.net/qnap-qtsquts-hero-sqlcve-2022-27596/
- https://cert.360.cn/warning/detail?id=201743c2a8063a1a3bb110e3956ce1f1
---

# QNAP Systems QTS 和 QuTS hero SQL注入致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/auYp38H5sPhWm9XpxZkUvT9E-K_UeAvAIsh1-c-KWPBEnvKHUPEg25wShx2JUMZOUKPVHEK2qly5IolSvQ0ieltVpDcK-yKadR8vfHTi4sXGSaYd0B12pGY7ByQTsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：QTS QuTS hero
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

QNAP Systems QTS和QNAP Systems QuTS hero都是中国威联通科技（QNAP Systems）公司的产品。QNAP Systems QTS是一个入门到中阶QNAP NAS 使用的操作系统。QNAP Systems QuTS hero是一个操作系统。 QNAP存在安全漏洞，该漏洞源于运行QuTS hero和QTS的设备允许远程攻击者注入恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.qnap.com/en/security-advisory/qsa-25-45
- https://nvd.nist.gov/vuln/detail/CVE-2025-62849
- https://juejin.cn/post/7585021315691986954
- https://cloud.tencent.com/developer/article/2604210
- https://www.sentinelone.com/vulnerability-database/cve-2025-62849/
- https://www.secrss.com/articles/51499
- https://zhuanlan.zhihu.com/p/603961121
- https://blog.nsfocus.net/qnap-qtsquts-hero-sqlcve-2022-27596/
- https://cert.360.cn/warning/detail?id=201743c2a8063a1a3bb110e3956ce1f1
