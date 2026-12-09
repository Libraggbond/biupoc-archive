---
title: Blitzjs Superjson 原型链污染远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: JSON
published: '2022-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r8m-KXLet0455raAa2gknPoYORLYSexF8LGPnKUzd7pysIglu49kJmBZE4DsWb7IgtQ9-WY0zP20jbYwMgALvmb8UQiE-HHWClcx_oVaTKAbmbr5
references:
- https://www.sonarsource.com/blog/blitzjs-prototype-pollution
- https://github.com/blitz-js/superjson/security/advisories/GHSA-5888-ffcr-r425
- https://nvd.nist.gov/vuln/detail/CVE-2022-23631
- https://avd.aliyun.com/detail?id=AVD-2022-23631
- https://nosec.org/m/share/5029.html
- https://www.venustech.com.cn/new_type/aqtg/20220722/24189.html
- https://github.com/advisories/GHSA-5888-ffcr-r425
- https://security.snyk.io/vuln/SNYK-JS-SUPERJSON-2397274
- https://www.zzwa.org.cn/4168/
- https://cn-sec.com/archives/1237550.html
---

# Blitzjs Superjson 原型链污染远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r8m-KXLet0455raAa2gknPoYORLYSexF8LGPnKUzd7pysIglu49kJmBZE4DsWb7IgtQ9-WY0zP20jbYwMgALvmb8UQiE-HHWClcx_oVaTKAbmbr5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：JSON
- **收录日期**：2022-02-21
- **PoC 状态**：Not yet public

## 描述

SuperJson是一个Json解析器和生成器，其设计遵循无语言特性，可以用任何编程语言实现；Blitz.js是一个全栈 React Web 框架，基于 Next.js 构建。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sonarsource.com/blog/blitzjs-prototype-pollution
- https://github.com/blitz-js/superjson/security/advisories/GHSA-5888-ffcr-r425
- https://nvd.nist.gov/vuln/detail/CVE-2022-23631
- https://avd.aliyun.com/detail?id=AVD-2022-23631
- https://nosec.org/m/share/5029.html
- https://www.venustech.com.cn/new_type/aqtg/20220722/24189.html
- https://github.com/advisories/GHSA-5888-ffcr-r425
- https://security.snyk.io/vuln/SNYK-JS-SUPERJSON-2397274
- https://www.zzwa.org.cn/4168/
- https://cn-sec.com/archives/1237550.html
