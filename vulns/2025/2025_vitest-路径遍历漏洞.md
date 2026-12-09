---
title: Vitest 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: vitejs
product: Vite
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ELFrmU7RoxAKtyqGTuk5sYKim5S8Bn49yJyoPW7UDOwreP4lLfl0FQPL3VU84Y8JLRk
references:
- https://github.com/vitest-dev/vitest/security/advisories/GHSA-8gvc-j273-4wm5
- https://nvd.nist.gov/vuln/detail/CVE-2025-24963
- https://security.snyk.io/vuln/SNYK-JS-VITEST-8688125
- https://www.sentinelone.com/vulnerability-database/cve-2025-24963/
- https://avd.aliyun.com/detail?id=AVD-2025-24963
- https://cve.imfht.com/vendor/vitest-dev
- https://vitest.dev/guide/browser/config.html#browser-api
---

# Vitest 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ELFrmU7RoxAKtyqGTuk5sYKim5S8Bn49yJyoPW7UDOwreP4lLfl0FQPL3VU84Y8JLRk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Vite
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

Vitest是Vitest开源的一个 Vite 支持的下一代测试框架。 Vitest存在路径遍历漏洞，该漏洞源于浏览器模式HTTP服务器上的__screenshot-error处理程序可响应文件系统上的任何文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vitest-dev/vitest/security/advisories/GHSA-8gvc-j273-4wm5
- https://nvd.nist.gov/vuln/detail/CVE-2025-24963
- https://security.snyk.io/vuln/SNYK-JS-VITEST-8688125
- https://www.sentinelone.com/vulnerability-database/cve-2025-24963/
- https://avd.aliyun.com/detail?id=AVD-2025-24963
- https://cve.imfht.com/vendor/vitest-dev
- https://vitest.dev/guide/browser/config.html#browser-api
