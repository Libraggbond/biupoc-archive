---
title: SonarQube 操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: sonarsource
product: SonarQube
published: '2025-10-02 00:25:56'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5BGJCICJwmiM_q9TzwjfMFr_yQcT5Rz1MBLBWfAJi1h2OPUgrRq01eY8ZVie0T_1bnTqnGs9-Eml1sOo8fpUGOzHrg
references:
- https://cve.imfht.com/detail/CVE-2025-59844
- https://juejin.cn/post/7626551706945044523
- https://github.com/SonarSource/sonarqube-scan-action/security/advisories/GHSA-f79p-9c5r-xg88
- https://nvd.nist.gov/vuln/detail/CVE-2025-58178
- https://www.knowsafe.com/ti/info/0/1000298
- https://github.com/advisories/GHSA-5xq9-5g24-4g6f
- https://community.sonarsource.com/t/security-advisory-sonarqube-scanner-github-action/147696
- https://vulners.com/vulnrichment/VULNRICHMENT:CVE-2025-59844
---

# SonarQube 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5BGJCICJwmiM_q9TzwjfMFr_yQcT5Rz1MBLBWfAJi1h2OPUgrRq01eY8ZVie0T_1bnTqnGs9-Eml1sOo8fpUGOzHrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SonarQube
- **收录日期**：2025-10-02 00:25:56
- **PoC 状态**：Not yet public

## 描述

SonarQube是Sonar开源的一个代码检查工具。 SonarQube 4.0.0版本至6.0.0之前版本存在操作系统命令注入漏洞，该漏洞源于Windows运行器上未对用户输入进行适当验证，可能导致任意命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-59844
- https://juejin.cn/post/7626551706945044523
- https://github.com/SonarSource/sonarqube-scan-action/security/advisories/GHSA-f79p-9c5r-xg88
- https://nvd.nist.gov/vuln/detail/CVE-2025-58178
- https://www.knowsafe.com/ti/info/0/1000298
- https://github.com/advisories/GHSA-5xq9-5g24-4g6f
- https://community.sonarsource.com/t/security-advisory-sonarqube-scanner-github-action/147696
- https://vulners.com/vulnrichment/VULNRICHMENT:CVE-2025-59844
